"""Modelo de dominio del modulo 2: expediente y versiones.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
Trazabilidad: F-03, F-04, RF-03, RF-04, RF-05, RN-01, RN-02.
"""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Mapping, Sequence

from contrato_tech.domain.identity import (
    ConflictError,
    Role,
    User,
    UserStatus,
    ValidationError,
    normalize_email,
    to_iso,
)

CONTRACT_CODE_PATTERN = re.compile(r"^CT-(?P<year>[0-9]{4})-(?P<seq>[0-9]{4})$")
CONTRACT_CODE_MAX_SEQUENCE = 9999

TITLE_MIN_LENGTH = 3
TITLE_MAX_LENGTH = 200
SCOPE_SUMMARY_MIN_LENGTH = 10
SCOPE_SUMMARY_MAX_LENGTH = 5_000
CHANGE_REASON_MIN_LENGTH = 10
CHANGE_REASON_MAX_LENGTH = 2_000
LEGAL_NAME_MIN_LENGTH = 2
LEGAL_NAME_MAX_LENGTH = 200
REPRESENTATIVE_MIN_LENGTH = 2
REPRESENTATIVE_MAX_LENGTH = 200
TAX_ID_MAX_LENGTH = 40
MAX_CONTENT_BYTES = 32 * 1024
MAX_PARTIES = 20
MAX_MEMBERS = 50

CLOSED_CONTRACT_MESSAGE = (
    "El contrato esta cerrado y no admite modificaciones ni nuevas versiones."
)
CLOSED_CONTRACT_CODE = "contract_closed"
ALREADY_ACTIVE_MESSAGE = "La version indicada ya es la version activa."
ALREADY_ACTIVE_CODE = "version_already_active"


class ContractStatus(str, Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    CLOSED = "closed"


class PartyType(str, Enum):
    CLIENT = "client"
    DEVELOPER = "developer"


class MemberRole(str, Enum):
    CLIENT = "client"
    DEVELOPER = "developer"
    REVIEWER = "reviewer"


class VersionEventType(str, Enum):
    CREATED = "created"
    ACTIVATED = "activated"
    SUPERSEDED = "superseded"


class ContractAuditAction(str, Enum):
    CONTRACT_CREATE = "contract_create"
    CONTRACT_UPDATE = "contract_update"
    VERSION_CREATE = "contract_version_create"
    VERSION_ACTIVATE = "contract_version_activate"


class ContractDenialReason(str, Enum):
    ROLE_NOT_ALLOWED = "role_not_allowed"
    NOT_MEMBER = "not_member"
    SELF_DECISION = "self_decision"


# ---------------------------------------------------------------------------
# Permisos por objeto y contrato
# ---------------------------------------------------------------------------


def _is_active(user: User) -> bool:
    return user.status is UserStatus.ACTIVE


def can_create_contract(user: User) -> bool:
    """AC-01, AC-02 y AC-03 pueden crear contratos.

    Decision del usuario (22/11/2026): AC-03 puede crear contratos, alineando
    la implementacion con la matriz O-01 de la propuesta funcional.
    """
    return _is_active(user) and user.role in {
        Role.ADMIN,
        Role.CLIENT,
        Role.DEVELOPER,
    }


def can_read_contract(user: User, *, is_member: bool) -> bool:
    """AC-01 lee todo; el resto solo si es miembro del contrato."""
    return _is_active(user) and (user.role is Role.ADMIN or is_member)


def can_update_contract(user: User, *, is_member: bool) -> bool:
    """Metadatos: AC-01 y AC-02 miembro."""
    if not _is_active(user):
        return False
    if user.role is Role.ADMIN:
        return True
    return user.role is Role.CLIENT and is_member


def can_create_version(user: User, *, is_member: bool) -> bool:
    """Versiones: AC-01, AC-02 y AC-03 miembro."""
    if not _is_active(user):
        return False
    if user.role is Role.ADMIN:
        return True
    return user.role in {Role.CLIENT, Role.DEVELOPER} and is_member


def can_activate_version(user: User, *, is_member: bool) -> bool:
    """Activacion: AC-01 y AC-02 miembro."""
    if not _is_active(user):
        return False
    if user.role is Role.ADMIN:
        return True
    return user.role is Role.CLIENT and is_member


def member_role_for(role: Role) -> MemberRole | None:
    """Membresia automatica del creador segun su rol global."""
    if role is Role.CLIENT:
        return MemberRole.CLIENT
    if role is Role.DEVELOPER:
        return MemberRole.DEVELOPER
    return None


# ---------------------------------------------------------------------------
# Validaciones de entrada
# ---------------------------------------------------------------------------


def _text(raw: object, *, field_name: str, minimum: int, maximum: int) -> str:
    if not isinstance(raw, str):
        raise ValidationError(f"{field_name} es obligatorio.")
    value = " ".join(raw.split())
    if not minimum <= len(value) <= maximum:
        raise ValidationError(
            f"{field_name} debe tener entre {minimum} y {maximum} caracteres."
        )
    if any(unicodedata.category(char).startswith("C") for char in value):
        raise ValidationError(f"{field_name} contiene caracteres no permitidos.")
    return value


def validate_title(raw: object) -> str:
    return _text(
        raw,
        field_name="El titulo del contrato",
        minimum=TITLE_MIN_LENGTH,
        maximum=TITLE_MAX_LENGTH,
    )


def validate_scope_summary(raw: object) -> str:
    return _text(
        raw,
        field_name="El resumen del alcance",
        minimum=SCOPE_SUMMARY_MIN_LENGTH,
        maximum=SCOPE_SUMMARY_MAX_LENGTH,
    )


def validate_change_reason(raw: object) -> str:
    return _text(
        raw,
        field_name="El motivo del cambio",
        minimum=CHANGE_REASON_MIN_LENGTH,
        maximum=CHANGE_REASON_MAX_LENGTH,
    )


def validate_legal_name(raw: object) -> str:
    return _text(
        raw,
        field_name="La razon social de la parte",
        minimum=LEGAL_NAME_MIN_LENGTH,
        maximum=LEGAL_NAME_MAX_LENGTH,
    )


def validate_representative(raw: object) -> str:
    return _text(
        raw,
        field_name="El representante de la parte",
        minimum=REPRESENTATIVE_MIN_LENGTH,
        maximum=REPRESENTATIVE_MAX_LENGTH,
    )


def validate_tax_id(raw: object) -> str | None:
    if raw is None:
        return None
    if not isinstance(raw, str):
        raise ValidationError("La identificacion fiscal no es valida.")
    value = raw.strip()
    if not value:
        return None
    if len(value) > TAX_ID_MAX_LENGTH:
        raise ValidationError(
            f"La identificacion fiscal no puede superar {TAX_ID_MAX_LENGTH} caracteres."
        )
    if any(unicodedata.category(char).startswith("C") for char in value):
        raise ValidationError("La identificacion fiscal contiene caracteres no permitidos.")
    return value


def parse_contract_status(raw: object) -> ContractStatus:
    if isinstance(raw, ContractStatus):
        return raw
    if isinstance(raw, str):
        try:
            return ContractStatus(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Estado no valido. Use draft, active o closed.")


def parse_party_type(raw: object) -> PartyType:
    if isinstance(raw, PartyType):
        return raw
    if isinstance(raw, str):
        try:
            return PartyType(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Tipo de parte no valido. Use client o developer.")


def parse_member_role(raw: object) -> MemberRole:
    if isinstance(raw, MemberRole):
        return raw
    if isinstance(raw, str):
        try:
            return MemberRole(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Rol de miembro no valido. Use client, developer o reviewer.")


def serialize_content(raw: object) -> str:
    """Valida que el contenido sea un objeto JSON y lo serializa de forma estable."""
    if raw is None:
        raise ValidationError("El contenido del contrato es obligatorio.")
    if not isinstance(raw, Mapping):
        raise ValidationError("El contenido del contrato debe ser un objeto JSON.")
    try:
        text = json.dumps(
            dict(raw), sort_keys=True, separators=(",", ":"), ensure_ascii=False
        )
    except (TypeError, ValueError):
        raise ValidationError(
            "El contenido del contrato no es serializable como JSON."
        ) from None
    if len(text.encode("utf-8")) > MAX_CONTENT_BYTES:
        raise ValidationError(
            f"El contenido del contrato no puede superar {MAX_CONTENT_BYTES} bytes."
        )
    return text


def deserialize_content(raw: str) -> dict[str, Any]:
    data = json.loads(raw)
    return data if isinstance(data, dict) else {}


def format_contract_code(year: int, sequence: int) -> str:
    if not 1 <= sequence <= CONTRACT_CODE_MAX_SEQUENCE:
        raise ConflictError(
            "Se agoto la numeracion de contratos para el anio.", code="code_exhausted"
        )
    return f"CT-{year:04d}-{sequence:04d}"


def code_sequence(code: str) -> int:
    match = CONTRACT_CODE_PATTERN.match(code)
    if match is None:
        raise ValueError(f"Codigo de contrato no valido: {code}")
    return int(match.group("seq"))


def validate_parties(raw: object) -> list[dict[str, Any]]:
    """Al menos un cliente y un desarrollador, sin duplicados (CA-RF-04)."""
    if not isinstance(raw, Sequence) or isinstance(raw, (str, bytes)):
        raise ValidationError("Debe indicar las partes del contrato.")
    if not 2 <= len(raw) <= MAX_PARTIES:
        raise ValidationError(
            f"El contrato debe tener entre 2 y {MAX_PARTIES} partes."
        )
    parties: list[dict[str, Any]] = []
    seen: set[tuple[PartyType, str]] = set()
    for item in raw:
        if not isinstance(item, Mapping):
            raise ValidationError("Cada parte debe ser un objeto JSON.")
        unknown = sorted(set(item) - {
            "party_type", "legal_name", "tax_id", "representative", "email", "user_id"
        })
        if unknown:
            raise ValidationError("Campos no permitidos en la parte: " + ", ".join(unknown))
        party_type = parse_party_type(item.get("party_type"))
        legal_name = validate_legal_name(item.get("legal_name"))
        key = (party_type, legal_name.casefold())
        if key in seen:
            raise ValidationError(
                "No se admiten partes duplicadas del mismo tipo con la misma razon social."
            )
        seen.add(key)
        user_id = item.get("user_id")
        if user_id is not None and not isinstance(user_id, str):
            raise ValidationError("El usuario vinculado a la parte no es valido.")
        parties.append(
            {
                "party_type": party_type,
                "legal_name": legal_name,
                "tax_id": validate_tax_id(item.get("tax_id")),
                "representative": validate_representative(item.get("representative")),
                "email": normalize_email(item.get("email")),
                "user_id": user_id or None,
            }
        )
    types = {party["party_type"] for party in parties}
    if PartyType.CLIENT not in types or PartyType.DEVELOPER not in types:
        raise ValidationError(
            "El contrato requiere al menos una parte cliente y una parte desarrollador."
        )
    return parties


def validate_members(raw: object) -> list[dict[str, Any]]:
    if raw is None:
        return []
    if not isinstance(raw, Sequence) or isinstance(raw, (str, bytes)):
        raise ValidationError("La lista de miembros no es valida.")
    if len(raw) > MAX_MEMBERS:
        raise ValidationError(f"No se admiten mas de {MAX_MEMBERS} miembros.")
    members: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in raw:
        if not isinstance(item, Mapping):
            raise ValidationError("Cada miembro debe ser un objeto JSON.")
        unknown = sorted(set(item) - {"user_id", "member_role"})
        if unknown:
            raise ValidationError(
                "Campos no permitidos en el miembro: " + ", ".join(unknown)
            )
        user_id = item.get("user_id")
        if not isinstance(user_id, str) or not user_id.strip():
            raise ValidationError("El miembro debe indicar user_id.")
        user_id = user_id.strip()
        if user_id in seen:
            raise ValidationError("No se admiten miembros duplicados.")
        seen.add(user_id)
        members.append(
            {"user_id": user_id, "member_role": parse_member_role(item.get("member_role"))}
        )
    return members


# ---------------------------------------------------------------------------
# Entidades
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Party:
    id: str
    party_type: PartyType
    legal_name: str
    tax_id: str | None
    representative: str
    email: str
    user_id: str | None

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "party_type": self.party_type.value,
            "legal_name": self.legal_name,
            "tax_id": self.tax_id,
            "representative": self.representative,
            "email": self.email,
            "user_id": self.user_id,
        }


@dataclass(frozen=True)
class Member:
    user_id: str
    member_role: MemberRole

    def public_dict(self) -> dict[str, object]:
        return {"user_id": self.user_id, "member_role": self.member_role.value}


@dataclass(frozen=True)
class Contract:
    id: str
    code: str
    title: str
    status: ContractStatus
    current_version_number: int
    created_by: str
    created_at: datetime
    updated_at: datetime

    @property
    def has_active_version(self) -> bool:
        return self.current_version_number > 0

    def is_closed(self) -> bool:
        return self.status is ContractStatus.CLOSED

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "code": self.code,
            "title": self.title,
            "status": self.status.value,
            "current_version_number": self.current_version_number,
            "has_active_version": self.has_active_version,
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class ContractVersion:
    id: str
    contract_id: str
    version_number: int
    title: str
    scope_summary: str
    content: Mapping[str, Any]
    change_reason: str
    created_by: str
    created_at: datetime

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "contract_id": self.contract_id,
            "version_number": self.version_number,
            "title": self.title,
            "scope_summary": self.scope_summary,
            "content": dict(self.content),
            "change_reason": self.change_reason,
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
        }


@dataclass(frozen=True)
class ContractDetail:
    """Contrato con sus partes y miembros."""

    contract: Contract
    parties: tuple[Party, ...]
    members: tuple[Member, ...]

    def public_dict(self) -> dict[str, object]:
        payload = self.contract.public_dict()
        payload["parties"] = [party.public_dict() for party in self.parties]
        payload["members"] = [member.public_dict() for member in self.members]
        return payload
