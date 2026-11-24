"""Modelo de dominio del modulo de identidad.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
Trazabilidad: RF-01, RF-02, RN-11, DP-25, F-01, F-02, F-22.1.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import Enum

EMAIL_MAX_LENGTH = 254
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
DISPLAY_NAME_MIN_LENGTH = 2
DISPLAY_NAME_MAX_LENGTH = 120
PASSWORD_MIN_LENGTH = 12
PASSWORD_MAX_LENGTH = 256

# Mensajes publicos: genericos y sin datos del usuario.
GENERIC_CREDENTIALS_MESSAGE = "Credenciales invalidas."
LOCKED_MESSAGE = "Cuenta bloqueada temporalmente. Intente de nuevo mas tarde."
INVALID_SESSION_MESSAGE = "Sesion no valida o expirada."
EXPIRED_SESSION_MESSAGE = "La sesion expiro. Inicie sesion de nuevo."
FORBIDDEN_MESSAGE = "No tiene permiso para realizar esta operacion."
SELF_ASSIGNMENT_MESSAGE = "No puede modificar su propio rol ni su propio estado."
SELF_ASSIGNMENT_CODE = "self_assignment_forbidden"
LAST_ADMIN_MESSAGE = (
    "La operacion dejaria el sistema sin administradores activos. "
    "Asigne otro administrador activo antes de continuar."
)
LAST_ADMIN_CODE = "last_admin_protected"


# ---------------------------------------------------------------------------
# Errores de dominio
# ---------------------------------------------------------------------------


class DomainError(Exception):
    """Error controlado con codigo estable para la API."""

    status = 400
    default_code = "bad_request"

    def __init__(self, message: str, *, code: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.code = code or self.default_code


class BadRequestError(DomainError):
    status = 400
    default_code = "bad_request"


class AuthenticationError(DomainError):
    status = 401
    default_code = "unauthenticated"


class ForbiddenError(DomainError):
    status = 403
    default_code = "forbidden"


class NotFoundError(DomainError):
    status = 404
    default_code = "not_found"


class MethodNotAllowedError(DomainError):
    status = 405
    default_code = "method_not_allowed"


class ConflictError(DomainError):
    status = 409
    default_code = "conflict"


class ValidationError(DomainError):
    status = 422
    default_code = "validation_error"


class LockedError(DomainError):
    status = 429
    default_code = "too_many_attempts"


# ---------------------------------------------------------------------------
# Roles, estado y permisos (RBAC por objeto)
# ---------------------------------------------------------------------------


class Role(str, Enum):
    ADMIN = "AC-01"
    CLIENT = "AC-02"
    DEVELOPER = "AC-03"
    REVIEWER = "AC-04"


ROLE_LABELS: dict[Role, str] = {
    Role.ADMIN: "Administrador",
    Role.CLIENT: "Cliente",
    Role.DEVELOPER: "Desarrollador",
    Role.REVIEWER: "Revisor/Auditor",
}


class UserStatus(str, Enum):
    ACTIVE = "active"
    DISABLED = "disabled"


class Permission(str, Enum):
    USERS_CREATE = "users:create"
    USERS_READ = "users:read"
    USERS_UPDATE = "users:update"


class AuditAction(str, Enum):
    LOGIN = "login"
    LOGOUT = "logout"
    USER_CREATE = "user_create"
    USER_UPDATE = "user_update"
    ACCESS_DENIED = "access_denied"


class AuditResult(str, Enum):
    SUCCESS = "success"
    FAILURE = "failure"
    DENIED = "denied"


ADMIN_PERMISSIONS = frozenset(
    {Permission.USERS_CREATE, Permission.USERS_READ, Permission.USERS_UPDATE}
)

#: Permisos por rol. Los roles no administrativos no gestionan usuarios.
ROLE_PERMISSIONS: dict[Role, frozenset[Permission]] = {
    Role.ADMIN: ADMIN_PERMISSIONS,
    Role.CLIENT: frozenset(),
    Role.DEVELOPER: frozenset(),
    Role.REVIEWER: frozenset(),
}


def permissions_for(role: Role) -> frozenset[Permission]:
    return ROLE_PERMISSIONS.get(role, frozenset())


def has_permission(user: "User", permission: Permission) -> bool:
    """Permiso por rol; un usuario deshabilitado no tiene permisos."""
    return user.status is UserStatus.ACTIVE and permission in permissions_for(user.role)


# ---------------------------------------------------------------------------
# Utilidades de fecha (formato de almacenamiento estable)
# ---------------------------------------------------------------------------


def to_iso(value: datetime) -> str:
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.astimezone(UTC).isoformat(timespec="microseconds")


def from_iso(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


# ---------------------------------------------------------------------------
# Validaciones de entrada
# ---------------------------------------------------------------------------


def normalize_email(raw: object) -> str:
    """Normaliza el correo para almacenarlo y compararlo."""
    if not isinstance(raw, str):
        raise ValidationError("El correo electronico es obligatorio.")
    value = unicodedata.normalize("NFKC", raw).strip().lower()
    if not value or len(value) > EMAIL_MAX_LENGTH or not EMAIL_PATTERN.match(value):
        raise ValidationError("El correo electronico no tiene un formato valido.")
    return value


def validate_display_name(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValidationError("El nombre visible es obligatorio.")
    value = " ".join(raw.split())
    if not DISPLAY_NAME_MIN_LENGTH <= len(value) <= DISPLAY_NAME_MAX_LENGTH:
        raise ValidationError(
            "El nombre visible debe tener entre "
            f"{DISPLAY_NAME_MIN_LENGTH} y {DISPLAY_NAME_MAX_LENGTH} caracteres."
        )
    if any(unicodedata.category(char).startswith("C") for char in value):
        raise ValidationError("El nombre visible contiene caracteres no permitidos.")
    return value


def validate_password(raw: object) -> str:
    if not isinstance(raw, str) or not raw:
        raise ValidationError("La contrasena es obligatoria.")
    if len(raw) < PASSWORD_MIN_LENGTH:
        raise ValidationError(
            f"La contrasena debe tener al menos {PASSWORD_MIN_LENGTH} caracteres."
        )
    if len(raw) > PASSWORD_MAX_LENGTH:
        raise ValidationError(
            f"La contrasena no puede superar {PASSWORD_MAX_LENGTH} caracteres."
        )
    if not raw.strip():
        raise ValidationError("La contrasena no puede estar formada solo por espacios.")
    return raw


def parse_role(raw: object) -> Role:
    if isinstance(raw, Role):
        return raw
    if isinstance(raw, str):
        try:
            return Role(raw.strip())
        except ValueError:
            pass
    raise ValidationError("Rol no valido. Use AC-01, AC-02, AC-03 o AC-04.")


def parse_status(raw: object) -> UserStatus:
    if isinstance(raw, UserStatus):
        return raw
    if isinstance(raw, str):
        try:
            return UserStatus(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Estado no valido. Use active o disabled.")


def ensure_can_modify_user(actor: "User", target_user_id: str) -> None:
    """RN-11: un administrador no cambia su propio rol ni su propio estado."""
    if actor.id == target_user_id:
        raise ForbiddenError(SELF_ASSIGNMENT_MESSAGE, code=SELF_ASSIGNMENT_CODE)


# ---------------------------------------------------------------------------
# Entidades
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class User:
    id: str
    email: str
    display_name: str
    role: Role
    status: UserStatus
    failed_attempts: int
    locked_until: datetime | None
    created_at: datetime
    updated_at: datetime
    password_hash: str = field(repr=False)
    password_salt: str = field(repr=False)
    password_iterations: int = field(repr=False)

    def is_locked(self, now: datetime) -> bool:
        return self.locked_until is not None and self.locked_until > now

    def public_dict(self) -> dict[str, object]:
        """Representacion sin datos sensibles (nunca hash ni sal)."""
        return {
            "id": self.id,
            "email": self.email,
            "display_name": self.display_name,
            "role": self.role.value,
            "role_label": ROLE_LABELS[self.role],
            "status": self.status.value,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class Session:
    id: str
    user_id: str
    token_hash: str = field(repr=False)
    created_at: datetime
    last_seen_at: datetime
    idle_expires_at: datetime
    absolute_expires_at: datetime
    ip: str | None
    user_agent: str | None
    revoked_at: datetime | None

    def is_expired(self, now: datetime) -> bool:
        return (
            self.revoked_at is not None
            or now >= self.idle_expires_at
            or now >= self.absolute_expires_at
        )
