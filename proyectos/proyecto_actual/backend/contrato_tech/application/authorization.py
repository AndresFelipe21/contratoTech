"""Autorizacion por rol y por objeto (RBAC).

La denegacion se registra siempre en la bitacora (CA-RF-02).
"""

from __future__ import annotations

from datetime import datetime
from typing import Callable

from contrato_tech.domain.identity import (
    AuditAction,
    AuditResult,
    FORBIDDEN_MESSAGE,
    ForbiddenError,
    Permission,
    User,
    has_permission,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.repositories import AuditRepository


class AuthorizationService:
    def __init__(
        self,
        *,
        db: Database,
        audit: AuditRepository,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._audit = audit
        self._now = now

    def require_permission(self, user: User, permission: Permission) -> None:
        """Exige un permiso concreto; registra y deniega si falta."""
        if has_permission(user, permission):
            return
        self.record_denial(
            actor_user_id=user.id,
            reason="permission_denied",
            permission=permission.value,
        )
        raise ForbiddenError(FORBIDDEN_MESSAGE)

    def record_denial(
        self,
        *,
        actor_user_id: str | None,
        reason: str,
        object_type: str | None = None,
        object_id: str | None = None,
        permission: str | None = None,
    ) -> None:
        metadata = {"reason": reason}
        if permission:
            metadata["permission"] = permission
        with self._db.transaction() as connection:
            self._audit.append(
                connection,
                occurred_at=self._now(),
                action=AuditAction.ACCESS_DENIED.value,
                result=AuditResult.DENIED.value,
                actor_user_id=actor_user_id,
                object_type=object_type,
                object_id=object_id,
                metadata=metadata,
            )
