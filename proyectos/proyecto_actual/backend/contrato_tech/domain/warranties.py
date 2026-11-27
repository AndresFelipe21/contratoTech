"""Modelo de dominio del modulo 6: garantias, soporte, defectos y correcciones.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
"""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass
from datetime import date, datetime
from enum import Enum
from typing import Sequence

from contrato_tech.domain.identity import Role, User, UserStatus, ValidationError, to_iso

TITLE_MIN_LENGTH = 3
TITLE_MAX_LENGTH = 200
CONDITIONS_MIN_LENGTH = 10
CONDITIONS_MAX_LENGTH = 5_000
DESCRIPTION_MIN_LENGTH = 10
DESCRIPTION_MAX_LENGTH = 5_000
SUMMARY_MIN_LENGTH = 5
SUMMARY_MAX_LENGTH = 3_000
EVIDENCE_NOTE_MIN_LENGTH = 3
EVIDENCE_NOTE_MAX_LENGTH = 2_000
CHANNEL_MIN_LENGTH = 2
CHANNEL_MAX_LENGTH = 80
MIN_CHANNELS = 1
MAX_CHANNELS = 10
MAX_SLA_HOURS = 8_760

WARRANTY_CLOSED_CODE = "warranty_closed"
WARRANTY_CLOSED_MESSAGE = "La garantia esta cerrada y no admite nuevos defectos ni cambios."
WARRANTY_SUSPENDED_CODE = "warranty_suspended"
WARRANTY_SUSPENDED_MESSAGE = "La garantia esta suspendida y no admite nuevos defectos."
WARRANTY_EXPIRED_CODE = "warranty_expired"
WARRANTY_EXPIRED_MESSAGE = "El periodo de garantia vencio para registrar nuevos defectos."
DEFECT_CLOSED_CODE = "defect_closed"
DEFECT_CLOSED_MESSAGE = "El defecto ya fue verificado o cerrado y no admite mas correcciones."
DEFECT_NOT_AWAITING_VERIFICATION_CODE = "defect_not_awaiting_verification"
DEFECT_NOT_AWAITING_VERIFICATION_MESSAGE = (
    "El defecto no tiene una correccion pendiente de verificacion."
)
INVALID_TRANSITION_CODE = "invalid_defect_transition"
INVALID_TRANSITION_MESSAGE = "La transicion solicitada no es valida para el estado actual del defecto."


class WarrantyStatus(str, Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    CLOSED = "closed"


class DefectSeverity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class DefectStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    FIX_SUBMITTED = "fix_submitted"
    VERIFIED = "verified"
    REJECTED = "rejected"
    CLOSED = "closed"


class CorrectionActionType(str, Enum):
    DIAGNOSIS = "diagnosis"
    FIX_SUBMITTED = "fix_submitted"
    VERIFICATION_ACCEPTED = "verification_accepted"
    VERIFICATION_REJECTED = "verification_rejected"
    DEFECT_REJECTED = "defect_rejected"
    REOPENED = "reopened"


class WarrantyAuditAction(str, Enum):
    WARRANTY_CREATE = "warranty_create"
    WARRANTY_UPDATE = "warranty_update"
    DEFECT_REPORT = "warranty_defect_report"
    CORRECTION_ADD = "warranty_correction_add"
    CORRECTION_VERIFY = "warranty_correction_verify"


# ---------------------------------------------------------------------------
# Permisos por rol y membresia
# ---------------------------------------------------------------------------


def _is_active(user: User) -> bool:
    return user.status is UserStatus.ACTIVE


def can_manage_warranty(user: User, *, is_member: bool) -> bool:
    """AC-01, AC-02 y AC-03 miembros pueden registrar/actualizar garantias y soporte."""
    if not _is_active(user):
        return False
    if user.role is Role.ADMIN:
        return True
    return user.role in {Role.CLIENT, Role.DEVELOPER} and is_member


def can_report_defect(user: User, *, is_member: bool) -> bool:
    """AC-01, AC-02 y AC-03 miembros pueden reportar defectos post-entrega."""
    return can_manage_warranty(user, is_member=is_member)


def can_submit_correction(user: User, *, is_member: bool) -> bool:
    """Desarrollador miembro o AC-01 miembro gestiona diagnosticos y correcciones."""
    if not _is_active(user) or not is_member:
        return False
    return user.role in {Role.ADMIN, Role.DEVELOPER}


def can_verify_correction(
    user: User, *, is_member: bool, is_correction_author: bool
) -> bool:
    """El cliente miembro verifica la correccion; nunca el autor de la correccion."""
    if not _is_active(user) or not is_member or is_correction_author:
        return False
    return user.role is Role.CLIENT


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


def validate_title(raw: object, *, label: str = "El titulo") -> str:
    return _text(raw, field_name=label, minimum=TITLE_MIN_LENGTH, maximum=TITLE_MAX_LENGTH)


def validate_support_conditions(raw: object) -> str:
    return _text(
        raw,
        field_name="Las condiciones de soporte",
        minimum=CONDITIONS_MIN_LENGTH,
        maximum=CONDITIONS_MAX_LENGTH,
    )


def validate_defect_description(raw: object) -> str:
    return _text(
        raw,
        field_name="La descripcion del defecto",
        minimum=DESCRIPTION_MIN_LENGTH,
        maximum=DESCRIPTION_MAX_LENGTH,
    )


def validate_summary(raw: object) -> str:
    return _text(
        raw,
        field_name="El resumen de la accion",
        minimum=SUMMARY_MIN_LENGTH,
        maximum=SUMMARY_MAX_LENGTH,
    )


def validate_optional_evidence_note(raw: object) -> str | None:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        return None
    return _text(
        raw,
        field_name="La nota de evidencia",
        minimum=EVIDENCE_NOTE_MIN_LENGTH,
        maximum=EVIDENCE_NOTE_MAX_LENGTH,
    )


def validate_date(raw: object, *, field_name: str) -> date:
    if not isinstance(raw, str) or not raw.strip():
        raise ValidationError(f"{field_name} es obligatoria en formato AAAA-MM-DD.")
    try:
        return date.fromisoformat(raw.strip())
    except ValueError as exc:
        raise ValidationError(
            f"{field_name} debe tener formato ISO AAAA-MM-DD."
        ) from exc


def validate_date_range(start_raw: object, end_raw: object) -> tuple[date, date]:
    start = validate_date(start_raw, field_name="La fecha de inicio")
    end = validate_date(end_raw, field_name="La fecha de fin")
    if end < start:
        raise ValidationError(
            "La fecha de fin de garantia no puede ser anterior a la fecha de inicio."
        )
    return start, end


def validate_sla_hours(
    raw: object, *, field_name: str, required: bool = True
) -> int | None:
    if raw is None:
        if required:
            raise ValidationError(f"{field_name} es obligatorio.")
        return None
    if isinstance(raw, bool) or not isinstance(raw, int):
        raise ValidationError(f"{field_name} debe ser un numero entero de horas.")
    if not 1 <= raw <= MAX_SLA_HOURS:
        raise ValidationError(
            f"{field_name} debe estar entre 1 y {MAX_SLA_HOURS} horas."
        )
    return raw


def validate_support_channels(raw: object) -> tuple[str, ...]:
    if not isinstance(raw, list):
        raise ValidationError("Los canales de soporte deben ser una lista.")
    if not MIN_CHANNELS <= len(raw) <= MAX_CHANNELS:
        raise ValidationError(
            f"Debe indicar entre {MIN_CHANNELS} y {MAX_CHANNELS} canales de soporte."
        )
    cleaned: list[str] = []
    seen: set[str] = set()
    for item in raw:
        channel = _text(
            item,
            field_name="Cada canal de soporte",
            minimum=CHANNEL_MIN_LENGTH,
            maximum=CHANNEL_MAX_LENGTH,
        )
        key = channel.casefold()
        if key in seen:
            raise ValidationError("Los canales de soporte no pueden repetirse.")
        seen.add(key)
        cleaned.append(channel)
    return tuple(cleaned)


def parse_warranty_status(raw: object) -> WarrantyStatus:
    if not isinstance(raw, str):
        raise ValidationError("El estado de la garantia debe ser active, suspended o closed.")
    try:
        return WarrantyStatus(raw.strip().lower())
    except ValueError as exc:
        raise ValidationError(
            "Estado de garantia invalido: use active, suspended o closed."
        ) from exc


def parse_severity(raw: object) -> DefectSeverity:
    if not isinstance(raw, str):
        raise ValidationError("La severidad debe ser critical, high, medium o low.")
    try:
        return DefectSeverity(raw.strip().lower())
    except ValueError as exc:
        raise ValidationError(
            "Severidad invalida: use critical, high, medium o low."
        ) from exc


def parse_correction_action(raw: object) -> CorrectionActionType:
    if not isinstance(raw, str):
        raise ValidationError(
            "La accion debe ser diagnosis, fix_submitted, defect_rejected o reopened."
        )
    try:
        action = CorrectionActionType(raw.strip().lower())
    except ValueError as exc:
        raise ValidationError("Tipo de accion de correccion invalido.") from exc
    if action in {
        CorrectionActionType.VERIFICATION_ACCEPTED,
        CorrectionActionType.VERIFICATION_REJECTED,
    }:
        raise ValidationError(
            "Las verificaciones deben registrarse mediante el endpoint de verificacion."
        )
    return action


def serialize_channels(channels: Sequence[str]) -> str:
    return json.dumps(list(channels), ensure_ascii=False)


def deserialize_channels(raw_json: str) -> tuple[str, ...]:
    data = json.loads(raw_json)
    if not isinstance(data, list):
        return ()
    return tuple(str(item) for item in data)


def next_status_for_correction(
    current: DefectStatus, action: CorrectionActionType
) -> DefectStatus:
    allowed: dict[tuple[DefectStatus, CorrectionActionType], DefectStatus] = {
        (DefectStatus.OPEN, CorrectionActionType.DIAGNOSIS): DefectStatus.IN_PROGRESS,
        (DefectStatus.OPEN, CorrectionActionType.FIX_SUBMITTED): DefectStatus.FIX_SUBMITTED,
        (DefectStatus.OPEN, CorrectionActionType.DEFECT_REJECTED): DefectStatus.REJECTED,
        (DefectStatus.IN_PROGRESS, CorrectionActionType.DIAGNOSIS): DefectStatus.IN_PROGRESS,
        (DefectStatus.IN_PROGRESS, CorrectionActionType.FIX_SUBMITTED): DefectStatus.FIX_SUBMITTED,
        (DefectStatus.IN_PROGRESS, CorrectionActionType.DEFECT_REJECTED): DefectStatus.REJECTED,
        (DefectStatus.REJECTED, CorrectionActionType.REOPENED): DefectStatus.OPEN,
    }
    target = allowed.get((current, action))
    if target is None:
        raise ValidationError(INVALID_TRANSITION_MESSAGE)
    return target


# ---------------------------------------------------------------------------
# Entidades
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Warranty:
    id: str
    contract_id: str
    contract_version_number: int
    deliverable_id: str | None
    title: str
    start_date: date
    end_date: date
    support_conditions: str
    support_channels: tuple[str, ...]
    response_sla_hours: int
    resolution_sla_hours: int | None
    status: WarrantyStatus
    created_by: str
    created_at: datetime
    updated_at: datetime

    def is_expired(self, *, as_of: date) -> bool:
        return as_of > self.end_date

    def is_in_period(self, *, as_of: date) -> bool:
        return self.start_date <= as_of <= self.end_date

    def to_dict(self, *, as_of: date) -> dict[str, object]:
        return {
            "id": self.id,
            "contract_id": self.contract_id,
            "contract_version_number": self.contract_version_number,
            "deliverable_id": self.deliverable_id,
            "title": self.title,
            "start_date": self.start_date.isoformat(),
            "end_date": self.end_date.isoformat(),
            "support_conditions": self.support_conditions,
            "support_channels": list(self.support_channels),
            "response_sla_hours": self.response_sla_hours,
            "resolution_sla_hours": self.resolution_sla_hours,
            "status": self.status.value,
            "expired": self.is_expired(as_of=as_of),
            "in_warranty_period": self.is_in_period(as_of=as_of),
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class WarrantyDefect:
    id: str
    warranty_id: str
    contract_id: str
    deliverable_id: str | None
    defect_number: int
    title: str
    description: str
    severity: DefectSeverity
    status: DefectStatus
    reported_by: str
    reported_at: datetime
    updated_at: datetime

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "warranty_id": self.warranty_id,
            "contract_id": self.contract_id,
            "deliverable_id": self.deliverable_id,
            "defect_number": self.defect_number,
            "title": self.title,
            "description": self.description,
            "severity": self.severity.value,
            "status": self.status.value,
            "reported_by": self.reported_by,
            "reported_at": to_iso(self.reported_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class WarrantyCorrection:
    id: str
    defect_id: str
    correction_number: int
    action_type: CorrectionActionType
    summary: str
    evidence_note: str | None
    created_by: str
    created_at: datetime

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "defect_id": self.defect_id,
            "correction_number": self.correction_number,
            "action_type": self.action_type.value,
            "summary": self.summary,
            "evidence_note": self.evidence_note,
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
        }
