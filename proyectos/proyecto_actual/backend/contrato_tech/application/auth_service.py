"""Casos de uso de autenticacion y sesion (RF-01, DP-25, F-01).

- Login con mensajes genericos (sin enumeracion de usuarios).
- Bloqueo temporal tras intentos fallidos.
- Sesiones con token opaco: solo se almacena su SHA-256.
- Expiracion por inactividad y absoluta, con reloj inyectable.
"""

from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable
from uuid import uuid4

from contrato_tech.config import Settings
from contrato_tech.domain.identity import (
    AuditAction,
    AuditResult,
    AuthenticationError,
    EXPIRED_SESSION_MESSAGE,
    GENERIC_CREDENTIALS_MESSAGE,
    INVALID_SESSION_MESSAGE,
    LOCKED_MESSAGE,
    LockedError,
    Session,
    User,
    UserStatus,
    normalize_email,
    ValidationError,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.repositories import (
    AuditRepository,
    SessionRepository,
    UserRepository,
)
from contrato_tech.infrastructure.security import (
    derive_csrf_token,
    dummy_verify,
    generate_session_token,
    hash_session_token,
    verify_password,
)

logger = logging.getLogger(__name__)

MAX_IP_LENGTH = 45
MAX_USER_AGENT_LENGTH = 300


@dataclass(frozen=True)
class AuthenticatedSession:
    user: User
    session: Session
    csrf_token: str
    token: str = field(repr=False)


def _email_fingerprint(email: str) -> str:
    """Huella no reversible para la bitacora (minimiza datos personales)."""
    return hashlib.sha256(email.encode("utf-8")).hexdigest()[:16]


def _clean(value: object, limit: int) -> str | None:
    if not isinstance(value, str):
        return None
    cleaned = value.strip()
    return cleaned[:limit] if cleaned else None


class AuthService:
    def __init__(
        self,
        *,
        db: Database,
        users: UserRepository,
        sessions: SessionRepository,
        audit: AuditRepository,
        settings: Settings,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._users = users
        self._sessions = sessions
        self._audit = audit
        self._settings = settings
        self._now = now

    # -- login --------------------------------------------------------------

    def login(
        self,
        email: object,
        password: object,
        *,
        ip: object = None,
        user_agent: object = None,
    ) -> AuthenticatedSession:
        now = self._now()
        client_ip = _clean(ip, MAX_IP_LENGTH)
        agent = _clean(user_agent, MAX_USER_AGENT_LENGTH)

        try:
            normalized = normalize_email(email)
        except ValidationError:
            dummy_verify(password if isinstance(password, str) else "", self._settings.password_iterations)
            raise AuthenticationError(GENERIC_CREDENTIALS_MESSAGE) from None

        if not isinstance(password, str) or not password:
            self._audit_failure(
                actor_user_id=None,
                now=now,
                reason="missing_password",
                email_fingerprint=_email_fingerprint(normalized),
                ip=client_ip,
            )
            raise AuthenticationError(GENERIC_CREDENTIALS_MESSAGE)

        with self._db.connect() as connection:
            user = self._users.get_by_email(connection, normalized)

        if user is None:
            # Mismo coste que una verificacion real para no filtrar existencia.
            dummy_verify(password, self._settings.password_iterations)
            self._audit_failure(
                actor_user_id=None,
                now=now,
                reason="unknown_user",
                email_fingerprint=_email_fingerprint(normalized),
                ip=client_ip,
            )
            raise AuthenticationError(GENERIC_CREDENTIALS_MESSAGE)

        if user.is_locked(now):
            dummy_verify(password, user.password_iterations)
            self._audit_failure(
                actor_user_id=user.id,
                now=now,
                reason="locked",
                ip=client_ip,
            )
            raise LockedError(LOCKED_MESSAGE)

        if user.status is not UserStatus.ACTIVE:
            dummy_verify(password, user.password_iterations)
            self._audit_failure(
                actor_user_id=user.id,
                now=now,
                reason="disabled",
                ip=client_ip,
            )
            raise AuthenticationError(GENERIC_CREDENTIALS_MESSAGE)

        if not verify_password(
            password, user.password_hash, user.password_salt, user.password_iterations
        ):
            attempts = user.failed_attempts + 1
            locked_until = None
            if attempts >= self._settings.max_failed_attempts:
                locked_until = now + self._settings.lock_duration
                attempts = 0
            with self._db.transaction() as connection:
                self._users.update_login_state(
                    connection,
                    user.id,
                    failed_attempts=attempts,
                    locked_until=locked_until,
                    updated_at=now,
                )
                self._audit.append(
                    connection,
                    occurred_at=now,
                    action=AuditAction.LOGIN.value,
                    result=AuditResult.FAILURE.value,
                    actor_user_id=user.id,
                    object_type="user",
                    object_id=user.id,
                    metadata={
                        "reason": "bad_password",
                        "failed_attempts": attempts,
                        "locked": locked_until is not None,
                        "ip": client_ip,
                    },
                )
            if locked_until is not None:
                raise LockedError(LOCKED_MESSAGE)
            raise AuthenticationError(GENERIC_CREDENTIALS_MESSAGE)

        token = generate_session_token()
        session = Session(
            id=uuid4().hex,
            user_id=user.id,
            token_hash=hash_session_token(token),
            created_at=now,
            last_seen_at=now,
            idle_expires_at=now + self._settings.session_idle,
            absolute_expires_at=now + self._settings.session_absolute,
            ip=client_ip,
            user_agent=agent,
            revoked_at=None,
        )
        with self._db.transaction() as connection:
            self._users.update_login_state(
                connection,
                user.id,
                failed_attempts=0,
                locked_until=None,
                updated_at=now,
            )
            self._sessions.add(connection, session)
            self._audit.append(
                connection,
                occurred_at=now,
                action=AuditAction.LOGIN.value,
                result=AuditResult.SUCCESS.value,
                actor_user_id=user.id,
                object_type="session",
                object_id=session.id,
                metadata={"ip": client_ip},
            )

        logger.info("Login correcto para el usuario %s", user.id)
        refreshed = User(
            id=user.id,
            email=user.email,
            display_name=user.display_name,
            role=user.role,
            status=user.status,
            failed_attempts=0,
            locked_until=None,
            created_at=user.created_at,
            updated_at=now,
            password_hash=user.password_hash,
            password_salt=user.password_salt,
            password_iterations=user.password_iterations,
        )
        return AuthenticatedSession(
            user=refreshed,
            session=session,
            csrf_token=derive_csrf_token(token),
            token=token,
        )

    # -- sesion actual ------------------------------------------------------

    def authenticate(self, token: object) -> AuthenticatedSession:
        if not isinstance(token, str) or not token:
            raise AuthenticationError(INVALID_SESSION_MESSAGE)
        now = self._now()
        token_hash = hash_session_token(token)

        with self._db.connect() as connection:
            session = self._sessions.get_by_token_hash(connection, token_hash)
            if session is None or session.revoked_at is not None:
                raise AuthenticationError(INVALID_SESSION_MESSAGE)
            user = self._users.get_by_id(connection, session.user_id)
            expired = session.is_expired(now)
            unavailable = user is None or user.status is not UserStatus.ACTIVE

        if expired or unavailable:
            with self._db.transaction() as connection:
                self._sessions.revoke(connection, session.id, revoked_at=now)
            if expired:
                raise AuthenticationError(EXPIRED_SESSION_MESSAGE)
            raise AuthenticationError(INVALID_SESSION_MESSAGE)

        idle_expires_at = now + self._settings.session_idle
        with self._db.transaction() as connection:
            self._sessions.touch(
                connection,
                session.id,
                last_seen_at=now,
                idle_expires_at=idle_expires_at,
            )

        updated = Session(
            id=session.id,
            user_id=session.user_id,
            token_hash=session.token_hash,
            created_at=session.created_at,
            last_seen_at=now,
            idle_expires_at=idle_expires_at,
            absolute_expires_at=session.absolute_expires_at,
            ip=session.ip,
            user_agent=session.user_agent,
            revoked_at=None,
        )
        return AuthenticatedSession(
            user=user,
            session=updated,
            csrf_token=derive_csrf_token(token),
            token=token,
        )

    # -- logout -------------------------------------------------------------

    def logout(self, token: object) -> None:
        if not isinstance(token, str) or not token:
            raise AuthenticationError(INVALID_SESSION_MESSAGE)
        now = self._now()
        token_hash = hash_session_token(token)
        with self._db.transaction() as connection:
            session = self._sessions.get_by_token_hash(connection, token_hash)
            if session is None or session.revoked_at is not None:
                raise AuthenticationError(INVALID_SESSION_MESSAGE)
            self._sessions.revoke(connection, session.id, revoked_at=now)
            self._audit.append(
                connection,
                occurred_at=now,
                action=AuditAction.LOGOUT.value,
                result=AuditResult.SUCCESS.value,
                actor_user_id=session.user_id,
                object_type="session",
                object_id=session.id,
                metadata={},
            )

    # -- utilidades ---------------------------------------------------------

    def _audit_failure(
        self,
        *,
        actor_user_id: str | None,
        now: datetime,
        reason: str,
        ip: str | None,
        email_fingerprint: str | None = None,
    ) -> None:
        metadata: dict[str, object] = {"reason": reason}
        if email_fingerprint:
            metadata["email_fingerprint"] = email_fingerprint
        if ip:
            metadata["ip"] = ip
        with self._db.transaction() as connection:
            self._audit.append(
                connection,
                occurred_at=now,
                action=AuditAction.LOGIN.value,
                result=AuditResult.FAILURE.value,
                actor_user_id=actor_user_id,
                object_type="user" if actor_user_id else None,
                object_id=actor_user_id,
                metadata=metadata,
            )
