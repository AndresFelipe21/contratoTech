"""Modelo de dominio del modulo 5: pagos contractuales, anticipos y cuotas.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
Deslinde legal: registra valores, condiciones, anticipos, cuotas y confirmaciones
de pago entre las partes; no capta, custodia ni intermedia dinero.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from enum import Enum
from typing import Any, Sequence

from contrato_tech.domain.identity import Role, User, ValidationError, to_iso

TITLE_MIN_LENGTH = 3
TITLE_MAX_LENGTH = 200
TERMS_MIN_LENGTH = 5
TERMS_MAX_LENGTH = 2_000
REFERENCE_MIN_LENGTH = 2
REFERENCE_MAX_LENGTH = 120
NOTE_MAX_LENGTH = 1_000
REJECTION_MIN_LENGTH = 5
MAX_AMOUNT_CENTS = 100_000_000_000_00  # 100 mil millones en centavos

PAYMENT_PLAN_REQUIRED_CODE = "payment_plan_required"
PAYMENT_PLAN_REQUIRED_MESSAGE = (
    "Debe registrar primero el valor contractual y las condiciones de pago."
)
PAYMENT_EXCEEDS_TOTAL_CODE = "payment_exceeds_contract_value"
PAYMENT_EXCEEDS_TOTAL_MESSAGE = (
    "La suma de anticipos y cuotas no puede superar el valor contractual."
)
PAYMENT_BELOW_SCHEDULED_CODE = "payment_below_scheduled"
PAYMENT_BELOW_SCHEDULED_MESSAGE = (
    "El valor contractual no puede ser menor al total ya programado en cuotas."
)
INSTALLMENT_NOT_PENDING_CODE = "installment_not_pending"
INSTALLMENT_NOT_PENDING_MESSAGE = (
    "Solo se pueden editar o eliminar cuotas en estado pendiente."
)
INSTALLMENT_NOT_REPORTED_CODE = "installment_not_reported"
INSTALLMENT_NOT_REPORTED_MESSAGE = (
    "La cuota no tiene un pago reportado pendiente de confirmacion."
)
INSTALLMENT_ALREADY_REPORTED_CODE = "installment_already_reported"
INSTALLMENT_ALREADY_REPORTED_MESSAGE = (
    "Esta cuota ya fue reportada o confirmada."
)
SELF_CONFIRMATION_CODE = "self_confirmation_forbidden"
SELF_CONFIRMATION_MESSAGE = (
    "Quien reporta el pago no puede confirmar ni rechazar su propia recepcion."
)


class Currency(str, Enum):
    COP = "COP"
    USD = "USD"


class InstallmentKind(str, Enum):
    ADVANCE = "advance"
    INSTALLMENT = "installment"


class InstallmentStatus(str, Enum):
    PENDING = "pending"
    REPORTED = "reported"
    CONFIRMED = "confirmed"


class PaymentMethod(str, Enum):
    TRANSFER = "transfer"
    PSE = "pse"
    CARD = "card"
    CASH = "cash"
    OTHER = "other"


class ConfirmationAction(str, Enum):
    CONFIRM = "confirm"
    REJECT = "reject"


class PaymentAuditAction(str, Enum):
    PLAN_UPSERT = "payment_plan_upsert"
    INSTALLMENT_CREATE = "payment_installment_create"
    INSTALLMENT_UPDATE = "payment_installment_update"
    INSTALLMENT_DELETE = "payment_installment_delete"
    INSTALLMENT_REPORT = "payment_installment_report"
    INSTALLMENT_CONFIRM = "payment_installment_confirm"
    INSTALLMENT_REJECT = "payment_installment_reject"


@dataclass(frozen=True)
class PaymentPlan:
    contract_id: str
    total_amount_cents: int
    currency: Currency
    payment_terms: str
    created_by: str
    created_at: datetime
    updated_at: datetime

    def public_dict(self) -> dict[str, Any]:
        return {
            "contract_id": self.contract_id,
            "total_amount_cents": self.total_amount_cents,
            "total_amount": cents_to_amount_str(self.total_amount_cents),
            "currency": self.currency.value,
            "payment_terms": self.payment_terms,
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


@dataclass(frozen=True)
class PaymentInstallment:
    id: str
    contract_id: str
    installment_number: int
    kind: InstallmentKind
    title: str
    amount_cents: int
    due_date: date | None
    deliverable_id: str | None
    status: InstallmentStatus
    payment_reference: str | None
    payment_method: PaymentMethod | None
    paid_at_date: date | None
    report_note: str | None
    reported_by: str | None
    reported_at: datetime | None
    confirmation_note: str | None
    confirmed_by: str | None
    confirmed_at: datetime | None
    last_rejection_reason: str | None
    last_rejected_by: str | None
    last_rejected_at: datetime | None
    created_by: str
    created_at: datetime
    updated_at: datetime

    def is_overdue(self, today: date) -> bool:
        return (
            self.status is InstallmentStatus.PENDING
            and self.due_date is not None
            and self.due_date < today
        )

    def public_dict(self, *, today: date | None = None) -> dict[str, Any]:
        overdue = self.is_overdue(today) if today is not None else False
        return {
            "id": self.id,
            "contract_id": self.contract_id,
            "installment_number": self.installment_number,
            "kind": self.kind.value,
            "title": self.title,
            "amount_cents": self.amount_cents,
            "amount": cents_to_amount_str(self.amount_cents),
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "deliverable_id": self.deliverable_id,
            "status": self.status.value,
            "overdue": overdue,
            "payment_reference": self.payment_reference,
            "payment_method": self.payment_method.value if self.payment_method else None,
            "paid_at_date": self.paid_at_date.isoformat() if self.paid_at_date else None,
            "report_note": self.report_note,
            "reported_by": self.reported_by,
            "reported_at": to_iso(self.reported_at) if self.reported_at else None,
            "confirmation_note": self.confirmation_note,
            "confirmed_by": self.confirmed_by,
            "confirmed_at": to_iso(self.confirmed_at) if self.confirmed_at else None,
            "last_rejection_reason": self.last_rejection_reason,
            "last_rejected_by": self.last_rejected_by,
            "last_rejected_at": (
                to_iso(self.last_rejected_at) if self.last_rejected_at else None
            ),
            "created_by": self.created_by,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }


def cents_to_amount_str(cents: int) -> str:
    whole, frac = divmod(cents, 100)
    return f"{whole}.{frac:02d}"


def parse_amount_to_cents(raw: object) -> int:
    if isinstance(raw, bool) or raw is None:
        raise ValidationError("El monto es obligatorio.")
    if isinstance(raw, int):
        dec = Decimal(raw)
    elif isinstance(raw, (float, str)):
        text = str(raw).strip().replace(",", ".")
        if not text:
            raise ValidationError("El monto es obligatorio.")
        try:
            dec = Decimal(text)
        except InvalidOperation:
            raise ValidationError("El monto debe ser un numero valido.") from None
    else:
        raise ValidationError("El monto debe ser un numero valido.")
    if not dec.is_finite() or dec <= 0:
        raise ValidationError("El monto debe ser mayor que cero.")
    if dec.as_tuple().exponent < -2:
        raise ValidationError("El monto admite maximo dos decimales.")
    cents = int((dec * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    if cents > MAX_AMOUNT_CENTS:
        raise ValidationError("El monto supera el limite permitido.")
    return cents


def parse_currency(raw: object) -> Currency:
    if isinstance(raw, Currency):
        return raw
    if isinstance(raw, str):
        try:
            return Currency(raw.strip().upper())
        except ValueError:
            pass
    raise ValidationError("Moneda no valida. Use COP o USD.")


def validate_payment_terms(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValidationError("Las condiciones de pago son obligatorias.")
    cleaned = " ".join(raw.split())
    if not TERMS_MIN_LENGTH <= len(cleaned) <= TERMS_MAX_LENGTH:
        raise ValidationError(
            f"Las condiciones de pago deben tener entre {TERMS_MIN_LENGTH} y {TERMS_MAX_LENGTH} caracteres."
        )
    return cleaned


def parse_installment_kind(raw: object) -> InstallmentKind:
    if isinstance(raw, InstallmentKind):
        return raw
    if isinstance(raw, str):
        try:
            return InstallmentKind(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Tipo de pago no valido. Use advance o installment.")


def validate_installment_title(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValidationError("El concepto del pago es obligatorio.")
    cleaned = " ".join(raw.split())
    if not TITLE_MIN_LENGTH <= len(cleaned) <= TITLE_MAX_LENGTH:
        raise ValidationError(
            f"El concepto debe tener entre {TITLE_MIN_LENGTH} y {TITLE_MAX_LENGTH} caracteres."
        )
    return cleaned


def validate_optional_date(raw: object, *, field_label: str = "fecha") -> date | None:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        return None
    if not isinstance(raw, str):
        raise ValidationError(f"La {field_label} debe usar formato AAAA-MM-DD.")
    try:
        return date.fromisoformat(raw.strip())
    except ValueError:
        raise ValidationError(
            f"La {field_label} debe usar formato AAAA-MM-DD."
        ) from None


def validate_required_date(raw: object, *, field_label: str = "fecha de pago") -> date:
    parsed = validate_optional_date(raw, field_label=field_label)
    if parsed is None:
        raise ValidationError(f"La {field_label} es obligatoria.")
    return parsed


def validate_optional_deliverable_id(raw: object) -> str | None:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        return None
    if not isinstance(raw, str):
        raise ValidationError("El identificador del entregable no es valido.")
    cleaned = raw.strip()
    if len(cleaned) > 64:
        raise ValidationError("El identificador del entregable no es valido.")
    return cleaned


def validate_payment_reference(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValidationError("La referencia o numero de comprobante es obligatorio.")
    cleaned = " ".join(raw.split())
    if not REFERENCE_MIN_LENGTH <= len(cleaned) <= REFERENCE_MAX_LENGTH:
        raise ValidationError(
            f"La referencia debe tener entre {REFERENCE_MIN_LENGTH} y {REFERENCE_MAX_LENGTH} caracteres."
        )
    return cleaned


def parse_payment_method(raw: object) -> PaymentMethod:
    if isinstance(raw, PaymentMethod):
        return raw
    if isinstance(raw, str):
        try:
            return PaymentMethod(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError(
        "Medio de pago no valido. Use transfer, pse, card, cash u other."
    )


def validate_optional_note(raw: object) -> str | None:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        return None
    if not isinstance(raw, str):
        raise ValidationError("La nota debe ser texto.")
    cleaned = raw.strip()
    if len(cleaned) > NOTE_MAX_LENGTH:
        raise ValidationError(
            f"La nota no puede superar {NOTE_MAX_LENGTH} caracteres."
        )
    return cleaned


def parse_confirmation_action(raw: object) -> ConfirmationAction:
    if isinstance(raw, ConfirmationAction):
        return raw
    if isinstance(raw, str):
        try:
            return ConfirmationAction(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Accion no valida. Use confirm o reject.")


def validate_rejection_note(raw: object) -> str:
    if not isinstance(raw, str):
        raise ValidationError("Debe indicar el motivo del rechazo del comprobante.")
    cleaned = raw.strip()
    if not REJECTION_MIN_LENGTH <= len(cleaned) <= NOTE_MAX_LENGTH:
        raise ValidationError(
            f"El motivo del rechazo debe tener entre {REJECTION_MIN_LENGTH} y {NOTE_MAX_LENGTH} caracteres."
        )
    return cleaned


def build_payment_summary(
    plan: PaymentPlan | None,
    installments: Sequence[PaymentInstallment],
    *,
    today: date,
) -> dict[str, Any]:
    scheduled = sum(item.amount_cents for item in installments)
    confirmed = sum(
        item.amount_cents
        for item in installments
        if item.status is InstallmentStatus.CONFIRMED
    )
    reported = sum(
        item.amount_cents
        for item in installments
        if item.status is InstallmentStatus.REPORTED
    )
    pending = sum(
        item.amount_cents
        for item in installments
        if item.status is InstallmentStatus.PENDING
    )
    overdue_count = sum(1 for item in installments if item.is_overdue(today))
    total = plan.total_amount_cents if plan is not None else 0
    unallocated = max(total - scheduled, 0)
    balance_to_confirm = max(total - confirmed, 0) if plan is not None else (reported + pending)
    return {
        "currency": plan.currency.value if plan is not None else None,
        "total_amount_cents": total,
        "total_amount": cents_to_amount_str(total),
        "scheduled_cents": scheduled,
        "scheduled_amount": cents_to_amount_str(scheduled),
        "unallocated_cents": unallocated,
        "unallocated_amount": cents_to_amount_str(unallocated),
        "confirmed_cents": confirmed,
        "confirmed_amount": cents_to_amount_str(confirmed),
        "reported_cents": reported,
        "reported_amount": cents_to_amount_str(reported),
        "pending_cents": pending,
        "pending_amount": cents_to_amount_str(pending),
        "balance_cents": balance_to_confirm,
        "balance_amount": cents_to_amount_str(balance_to_confirm),
        "total_count": len(installments),
        "pending_count": sum(
            1 for item in installments if item.status is InstallmentStatus.PENDING
        ),
        "reported_count": sum(
            1 for item in installments if item.status is InstallmentStatus.REPORTED
        ),
        "confirmed_count": sum(
            1 for item in installments if item.status is InstallmentStatus.CONFIRMED
        ),
        "overdue_count": overdue_count,
    }


# -- Matriz de permisos ----------------------------------------------------


def can_manage_payments(user: User, *, is_member: bool) -> bool:
    """AC-01 o AC-02 miembro configuran plan, condiciones y cuotas."""
    if user.role is Role.ADMIN:
        return True
    return user.role is Role.CLIENT and is_member


def can_report_payment(user: User, *, is_member: bool) -> bool:
    """AC-01 o AC-02 miembro reportan el pago realizado."""
    if user.role is Role.ADMIN:
        return True
    return user.role is Role.CLIENT and is_member


def can_confirm_payment(user: User, *, is_member: bool) -> bool:
    """AC-01 o AC-03 miembro confirman o rechazan la recepcion del pago."""
    if user.role is Role.ADMIN:
        return True
    return user.role is Role.DEVELOPER and is_member
