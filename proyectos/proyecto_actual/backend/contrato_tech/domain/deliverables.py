"""Modelo de dominio del modulo 3: alcance, entregables y aceptacion.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
Trazabilidad: F-05, F-06, F-07, RF-06, RF-07, RF-13, RF-14, RN-03, RN-05,
RN-06, DP-04, DP-07.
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
DESCRIPTION_MIN_LENGTH = 10
DESCRIPTION_MAX_LENGTH = 5_000
EVIDENCE_NOTE_MIN_LENGTH = 5
EVIDENCE_NOTE_MAX_LENGTH = 2_000
OBSERVATIONS_MIN_LENGTH = 3
OBSERVATIONS_MAX_LENGTH = 2_000
CRITERION_MIN_LENGTH = 3
CRITERION_MAX_LENGTH = 500
MIN_CRITERIA = 1
MAX_CRITERIA = 20

DELIVERABLE_NOT_PENDING_CODE = "deliverable_not_pending"
DELIVERABLE_NOT_PENDING_MESSAGE = (
    "El entregable ya tiene envios o decision: solo se edita en estado pendiente."
)
DELIVERABLE_ACCEPTED_CODE = "deliverable_accepted"
DELIVERABLE_ACCEPTED_MESSAGE = (
    "El entregable fue aceptado y no admite nuevos envios."
)
AWAITING_DECISION_CODE = "deliverable_awaiting_decision"
AWAITING_DECISION_MESSAGE = (
    "El entregable ya tiene un envio pendiente de decision."
)
SUBMISSION_DECIDED_CODE = "submission_already_decided"
SUBMISSION_DECIDED_MESSAGE = "El envio indicado ya tiene una decision registrada."
OBSERVATIONS_REQUIRED_MESSAGE = (
    "Las observaciones son obligatorias cuando se rechaza una entrega."
)


class DeliverableStatus(str, Enum):
    PENDING = "pending"
    SUBMITTED = "submitted"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class SubmissionStatus(str, Enum):
    SUBMITTED = "submitted"
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class Decision(str, Enum):
    ACCEPTED = "accepted"
    REJECTED = "rejected"


class DeliverableAuditAction(str, Enum):
    DELIVERABLE_CREATE = "deliverable_create"
    DELIVERABLE_UPDATE = "deliverable_update"
    DELIVERABLE_SUBMIT = "deliverable_submit"
    DELIVERABLE_ACCEPT = "deliverable_accept"
    DELIVERABLE_REJECT = "deliverable_reject"


# ---------------------------------------------------------------------------
# Permisos por objeto y contrato
# ---------------------------------------------------------------------------


def _is_active(user: User) -> bool:
    return user.status is UserStatus.ACTIVE


def can_create_deliverable(user: User, *, is_member: bool) -> bool:
    """AC-01, AC-02 y AC-03 miembros pueden definir entregables."""
    if not _is_active(user):
        return False
    if user.role is Role.ADMIN:
        return True
    return user.role in {Role.CLIENT, Role.DEVELOPER} and is_member


def can_update_deliverable(user: User, *, is_member: bool) -> bool:
    return can_create_deliverable(user, is_member=is_member)


def can_submit_deliverable(user: User, *, is_member: bool) -> bool:
    """Envia el desarrollador miembro; AC-01 solo si es miembro."""
    if not _is_active(user) or not is_member:
        return False
    return user.role in {Role.ADMIN, Role.DEVELOPER}


def can_decide_deliverable(
    user: User, *, is_member: bool, is_submitter: bool
) -> bool:
    """Decide AC-02 miembro; nunca el autor del envio (DP-04)."""
    if not _is_active(user) or not is_member or is_submitter:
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


def validate_title(raw: object) -> str:
    return _text(
        raw,
        field_name="El titulo del entregable",
        minimum=TITLE_MIN_LENGTH,
        maximum=TITLE_MAX_LENGTH,
    )


def validate_description(raw: object) -> str:
    return _text(
        raw,
        field_name="La descripcion del entregable",
        minimum=DESCRIPTION_MIN_LENGTH,
        maximum=DESCRIPTION_MAX_LENGTH,
    )


def validate_evidence_note(raw: object) -> str:
    return _text(
        raw,
        field_name="La nota de entrega",
        minimum=EVIDENCE_NOTE_MIN_LENGTH,
        maximum=EVIDENCE_NOTE_MAX_LENGTH,
    )


def validate_criteria(raw: object) -> tuple[str, ...]:
    """Lista de 1 a 20 criterios de aceptacion verificables."""
    if not isinstance(raw, Sequence) or isinstance(raw, (str, bytes)):
        raise ValidationError("Los criterios de aceptacion deben ser una lista.")
    if not MIN_CRITERIA <= len(raw) <= MAX_CRITERIA:
        raise ValidationError(
            f"El entregable debe tener entre {MIN_CRITERIA} y {MAX_CRITERIA} criterios."
        )
    criteria: list[str] = []
    for item in raw:
        criteria.append(
            _text(
                item,
                field_name="Cada criterio de aceptacion",
                minimum=CRITERION_MIN_LENGTH,
                maximum=CRITERION_MAX_LENGTH,
            )
        )
    if len(set(criteria)) != len(criteria):
        raise ValidationError("No se admiten criterios de aceptacion duplicados.")
    return tuple(criteria)


def validate_due_date(raw: object) -> date | None:
    if raw is None:
        return None
    if isinstance(raw, datetime):
        return raw.date()
    if isinstance(raw, date):
        return raw
    if not isinstance(raw, str) or not raw.strip():
        raise ValidationError(
            "La fecha de vencimiento debe usar el formato AAAA-MM-DD."
        )
    try:
        return date.fromisoformat(raw.strip())
    except ValueError:
        raise ValidationError(
            "La fecha de vencimiento debe usar el formato AAAA-MM-DD."
        ) from None


def parse_decision(raw: object) -> Decision:
    if isinstance(raw, Decision):
        return raw
    if isinstance(raw, str):
        try:
            return Decision(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Decision no valida. Use accepted o rejected.")


def validate_observations(raw: object, *, required: bool) -> str | None:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        if required:
            raise ValidationError(OBSERVATIONS_REQUIRED_MESSAGE)
        return None
    if not isinstance(raw, str):
        raise ValidationError("Las observaciones no son validas.")
    value = " ".join(raw.split())
    if required and len(value) < OBSERVATIONS_MIN_LENGTH:
        raise ValidationError(
            f"Las observaciones deben tener al menos {OBSERVATIONS_MIN_LENGTH} caracteres."
        )
    if len(value) > OBSERVATIONS_MAX_LENGTH:
        raise ValidationError(
            f"Las observaciones no pueden superar {OBSERVATIONS_MAX_LENGTH} caracteres."
        )
    if any(unicodedata.category(char).startswith("C") for char in value):
        raise ValidationError("Las observaciones contienen caracteres no permitidos.")
    return value or None


def serialize_criteria(criteria: Sequence[str]) -> str:
    return json.dumps(list(criteria), ensure_ascii=False, separators=(",", ":"))


def deserialize_criteria(raw: str) -> tuple[str, ...]:
    data = json.loads(raw)
    if not isinstance(data, list):
        return ()
    return tuple(str(item) for item in data)


# ---------------------------------------------------------------------------
# Entidades
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Deliverable:
    id: str
    contract_id: str
    contract_version_number: int
    title: str
    description: str
    acceptance_criteria: tuple[str, ...]
    due_date: date | None
    status: DeliverableStatus
    created_by: str
    created_at: datetime
    updated_at: datetime

    def is_overdue(self, today: date) -> bool:
        """Vencido sin decision: sigue `submitted`; nunca acepta por silencio."""
        return (
            self.status is DeliverableStatus.SUBMITTED
            and self.due_date is not None
            and today > self.due_date
        )

    def public_dict(self, *, today: date) -> dict[str, object]:
        return {
            "id": self.id,
            "contract_id": self.contract_id,
            "contract_version_number": self.contract_version_number,
            "title": self.title,
            "description": self.description,
            "acceptance_criteria": list(self.acceptance_criteria),
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "status": self.status.value,
            "overdue": self.is_overdue(today),
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class Submission:
    id: str
    deliverable_id: str
    submission_number: int
    submitted_by: str
    submitted_at: datetime
    evidence_note: str
    status: SubmissionStatus

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "deliverable_id": self.deliverable_id,
            "submission_number": self.submission_number,
            "submitted_by": self.submitted_by,
            "submitted_at": to_iso(self.submitted_at),
            "evidence_note": self.evidence_note,
            "status": self.status.value,
        }


@dataclass(frozen=True)
class DeliverableDecision:
    id: str
    submission_id: str
    decision: Decision
    observations: str | None
    decided_by: str
    decided_at: datetime

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "submission_id": self.submission_id,
            "decision": self.decision.value,
            "observations": self.observations,
            "decided_by": self.decided_by,
            "decided_at": to_iso(self.decided_at),
        }


def decision_audit_action(decision: Decision) -> DeliverableAuditAction:
    return (
        DeliverableAuditAction.DELIVERABLE_ACCEPT
        if decision is Decision.ACCEPTED
        else DeliverableAuditAction.DELIVERABLE_REJECT
    )


def status_for_decision(decision: Decision) -> DeliverableStatus:
    return (
        DeliverableStatus.ACCEPTED
        if decision is Decision.ACCEPTED
        else DeliverableStatus.REJECTED
    )


def submission_status_for_decision(decision: Decision) -> SubmissionStatus:
    return (
        SubmissionStatus.ACCEPTED
        if decision is Decision.ACCEPTED
        else SubmissionStatus.REJECTED
    )
