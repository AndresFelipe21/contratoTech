"""Casos de uso de administracion de usuarios (RF-02, F-22.1, RN-11).

Solo AC-01 puede crear, listar y modificar usuarios. Un administrador no puede
modificar su propio rol ni su propio estado (RN-11).
"""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime
from typing import Callable
from uuid import uuid4

from contrato_tech.application.auth_service import AuthenticatedSession
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.config import Settings
from contrato_tech.domain.identity import (
    AuditAction,
    AuditResult,
    ConflictError,
    LAST_ADMIN_CODE,
    LAST_ADMIN_MESSAGE,
    NotFoundError,
    Permission,
    Role,
    ForbiddenError,
    User,
    UserStatus,
    ValidationError,
    ensure_can_modify_user,
    normalize_email,
    parse_role,
    parse_status,
    validate_display_name,
    validate_password,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.repositories import (
    AuditRepository,
    SessionRepository,
    UserRepository,
)
from contrato_tech.infrastructure.security import hash_password


class UserService:
    def __init__(
        self,
        *,
        db: Database,
        users: UserRepository,
        sessions: SessionRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        settings: Settings,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._users = users
        self._sessions = sessions
        self._audit = audit
        self._authorization = authorization
        self._settings = settings
        self._now = now

    # -- alta inicial (solo CLI local / pruebas) ----------------------------

    def bootstrap_user(
        self,
        *,
        email: object,
        display_name: object,
        password: object,
        role: object,
        source: str = "cli",
    ) -> User:
        """Alta sin actor autenticado. No se expone por HTTP."""
        now = self._now()
        user = self._prepare_user(
            email=email,
            display_name=display_name,
            password=password,
            role=role,
            now=now,
        )
        return self._persist_new_user(
            user, actor_user_id=None, source=source, now=now
        )

    def register_user(
        self,
        *,
        email: object,
        display_name: object,
        password: object,
        role: object = Role.CLIENT,
    ) -> User:
        """Autorregistro publico limitado a roles no privilegiados (AC-02/AC-03)."""
        target_role = Role.CLIENT if role is None else parse_role(role)
        if target_role not in {Role.CLIENT, Role.DEVELOPER}:
            raise ForbiddenError(
                "Solo se permite el registro como cliente o desarrollador."
            )
        now = self._now()
        user = self._prepare_user(
            email=email,
            display_name=display_name,
            password=password,
            role=target_role,
            now=now,
        )
        return self._persist_new_user(
            user, actor_user_id=None, source="self_register", now=now
        )

    # -- casos de uso autenticados ------------------------------------------

    def create_user(
        self,
        auth: AuthenticatedSession,
        *,
        email: object,
        display_name: object,
        password: object,
        role: object,
    ) -> User:
        self._authorization.require_permission(auth.user, Permission.USERS_CREATE)
        now = self._now()
        user = self._prepare_user(
            email=email,
            display_name=display_name,
            password=password,
            role=role,
            now=now,
        )
        return self._persist_new_user(
            user, actor_user_id=auth.user.id, source="api", now=now
        )

    def list_users(
        self, auth: AuthenticatedSession, *, limit: int = 100, offset: int = 0
    ) -> tuple[list[User], int]:
        self._authorization.require_permission(auth.user, Permission.USERS_READ)
        with self._db.connect() as connection:
            users = self._users.list(connection, limit=limit, offset=offset)
            total = self._users.count(connection)
        return users, total

    def update_user(
        self,
        auth: AuthenticatedSession,
        user_id: str,
        *,
        role: object = None,
        status: object = None,
    ) -> User:
        self._authorization.require_permission(auth.user, Permission.USERS_UPDATE)

        if role is None and status is None:
            raise ValidationError("Debe indicar el rol o el estado a modificar.")
        new_role = parse_role(role) if role is not None else None
        new_status = parse_status(status) if status is not None else None

        now = self._now()
        with self._db.connect() as connection:
            target = self._users.get_by_id(connection, user_id)

        if target is None:
            raise NotFoundError("El usuario no existe.")

        # RN-11: prohibicion de autoasignacion (se registra la denegacion).
        try:
            ensure_can_modify_user(auth.user, target.id)
        except ForbiddenError as exc:
            self._authorization.record_denial(
                actor_user_id=auth.user.id,
                reason="self_assignment",
                object_type="user",
                object_id=target.id,
            )
            raise exc

        final_role = new_role if new_role is not None else target.role
        final_status = new_status if new_status is not None else target.status
        if final_role == target.role and final_status == target.status:
            return target

        loses_admin = (
            target.role is Role.ADMIN
            and target.status is UserStatus.ACTIVE
            and (final_role is not Role.ADMIN or final_status is not UserStatus.ACTIVE)
        )

        with self._db.transaction() as connection:
            # VP-S-04: se comprueba dentro de la transaccion para cubrir la
            # carrera entre dos administradores que se degradan a la vez.
            if loses_admin and self._users.count_active_admins(
                connection, excluding_user_id=target.id
            ) == 0:
                raise ConflictError(LAST_ADMIN_MESSAGE, code=LAST_ADMIN_CODE)
            self._users.update_role_status(
                connection,
                target.id,
                role=final_role,
                status=final_status,
                updated_at=now,
            )
            # DP-25: cambiar rol o estado invalida las sesiones abiertas.
            self._sessions.revoke_all_for_user(connection, target.id, revoked_at=now)
            self._audit.append(
                connection,
                occurred_at=now,
                action=AuditAction.USER_UPDATE.value,
                result=AuditResult.SUCCESS.value,
                actor_user_id=auth.user.id,
                object_type="user",
                object_id=target.id,
                metadata={
                    "previous_role": target.role.value,
                    "role": final_role.value,
                    "previous_status": target.status.value,
                    "status": final_status.value,
                },
            )

        return replace(
            target, role=final_role, status=final_status, updated_at=now
        )

    # -- utilidades ---------------------------------------------------------

    def _prepare_user(
        self,
        *,
        email: object,
        display_name: object,
        password: object,
        role: object,
        now: datetime,
    ) -> User:
        normalized_email = normalize_email(email)
        name = validate_display_name(display_name)
        valid_password = validate_password(password)
        parsed_role = parse_role(role)
        password_hash, password_salt, iterations = hash_password(
            valid_password, iterations=self._settings.password_iterations
        )
        return User(
            id=uuid4().hex,
            email=normalized_email,
            display_name=name,
            role=parsed_role,
            status=UserStatus.ACTIVE,
            failed_attempts=0,
            locked_until=None,
            created_at=now,
            updated_at=now,
            password_hash=password_hash,
            password_salt=password_salt,
            password_iterations=iterations,
        )

    def _persist_new_user(
        self,
        user: User,
        *,
        actor_user_id: str | None,
        source: str,
        now: datetime,
    ) -> User:
        with self._db.transaction() as connection:
            if self._users.get_by_email(connection, user.email) is not None:
                raise ConflictError("Ya existe un usuario con ese correo electronico.")
            self._users.add(connection, user)
            self._audit.append(
                connection,
                occurred_at=now,
                action=AuditAction.USER_CREATE.value,
                result=AuditResult.SUCCESS.value,
                actor_user_id=actor_user_id,
                object_type="user",
                object_id=user.id,
                metadata={"role": user.role.value, "source": source},
            )
        return user


def create_bootstrap_admin(
    service: UserService,
    *,
    email: object,
    display_name: object,
    password: object,
) -> User:
    """Atajo para el primer administrador (CLI y pruebas)."""
    return service.bootstrap_user(
        email=email,
        display_name=display_name,
        password=password,
        role=Role.ADMIN,
        source="bootstrap",
    )
