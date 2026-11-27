"""Casos de uso del modulo 5: pagos contractuales, anticipos y cuotas."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Callable
from uuid import uuid4

from contrato_tech.application.auth_service import AuthenticatedSession
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.domain.contracts import (
    CLOSED_CONTRACT_CODE,
    CLOSED_CONTRACT_MESSAGE,
    Contract,
    ContractDenialReason,
    can_read_contract,
)
from contrato_tech.domain.identity import (
    FORBIDDEN_MESSAGE,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    Role,
    ValidationError,
)
from contrato_tech.domain.payments import (
    INSTALLMENT_ALREADY_REPORTED_CODE,
    INSTALLMENT_ALREADY_REPORTED_MESSAGE,
    INSTALLMENT_NOT_PENDING_CODE,
    INSTALLMENT_NOT_PENDING_MESSAGE,
    INSTALLMENT_NOT_REPORTED_CODE,
    INSTALLMENT_NOT_REPORTED_MESSAGE,
    PAYMENT_BELOW_SCHEDULED_CODE,
    PAYMENT_BELOW_SCHEDULED_MESSAGE,
    PAYMENT_EXCEEDS_TOTAL_CODE,
    PAYMENT_EXCEEDS_TOTAL_MESSAGE,
    PAYMENT_PLAN_REQUIRED_CODE,
    PAYMENT_PLAN_REQUIRED_MESSAGE,
    SELF_CONFIRMATION_CODE,
    SELF_CONFIRMATION_MESSAGE,
    ConfirmationAction,
    InstallmentKind,
    InstallmentStatus,
    PaymentAuditAction,
    PaymentInstallment,
    PaymentPlan,
    build_payment_summary,
    can_confirm_payment,
    can_manage_payments,
    can_report_payment,
    parse_amount_to_cents,
    parse_confirmation_action,
    parse_currency,
    parse_installment_kind,
    parse_payment_method,
    validate_installment_title,
    validate_optional_date,
    validate_optional_deliverable_id,
    validate_optional_note,
    validate_payment_reference,
    validate_payment_terms,
    validate_rejection_note,
    validate_required_date,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import ContractRepository
from contrato_tech.infrastructure.db import Database, PostgresDatabase
from contrato_tech.infrastructure.deliverable_repositories import DeliverableRepository
from contrato_tech.infrastructure.payment_repositories import PaymentRepository
from contrato_tech.infrastructure.repositories import AuditRepository

UNSET: object = object()


class PaymentService:
    def __init__(
        self,
        *,
        db: Database | PostgresDatabase,
        contracts: ContractRepository,
        deliverables: DeliverableRepository,
        payments: PaymentRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._contracts = contracts
        self._deliverables = deliverables
        self._payments = payments
        self._audit = audit
        self._authorization = authorization
        self._now = now

    def get_overview(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_read_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=ContractDenialReason.NOT_MEMBER.value,
                permission="payments:read",
                contract_id=contract.id,
            )
        today = self._now().date()
        with self._db.connect() as connection:
            plan = self._payments.get_plan(connection, contract.id)
            installments = self._payments.list_installments(connection, contract.id)
        return {
            "plan": plan.public_dict() if plan is not None else None,
            "installments": [item.public_dict(today=today) for item in installments],
            "summary": build_payment_summary(plan, installments, today=today),
        }

    def upsert_plan(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        total_amount: object,
        currency: object,
        payment_terms: object,
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_payments(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.CLIENT}),
                permission="payments:manage",
                contract_id=contract.id,
            )
        self._ensure_open(contract)

        amount_cents = parse_amount_to_cents(total_amount)
        parsed_currency = parse_currency(currency)
        valid_terms = validate_payment_terms(payment_terms)
        now = self._now()

        with self._db.transaction() as connection:
            existing_installments = self._payments.list_installments(
                connection, contract.id
            )
            scheduled = sum(item.amount_cents for item in existing_installments)
            if amount_cents < scheduled:
                raise ConflictError(
                    PAYMENT_BELOW_SCHEDULED_MESSAGE,
                    code=PAYMENT_BELOW_SCHEDULED_CODE,
                )
            plan = self._payments.upsert_plan(
                connection,
                PaymentPlan(
                    contract_id=contract.id,
                    total_amount_cents=amount_cents,
                    currency=parsed_currency,
                    payment_terms=valid_terms,
                    created_by=auth.user.id,
                    created_at=now,
                    updated_at=now,
                ),
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=PaymentAuditAction.PLAN_UPSERT.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_plan",
                object_id=contract.id,
                metadata={
                    "currency": plan.currency.value,
                    "total_amount_cents": plan.total_amount_cents,
                },
            )
        return self.get_overview(auth, contract.id)

    def create_installment(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        kind: object,
        title: object,
        amount: object,
        due_date: object = None,
        deliverable_id: object = None,
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_payments(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.CLIENT}),
                permission="payments:manage",
                contract_id=contract.id,
            )
        self._ensure_open(contract)

        parsed_kind = parse_installment_kind(kind)
        valid_title = validate_installment_title(title)
        amount_cents = parse_amount_to_cents(amount)
        valid_due_date = validate_optional_date(due_date, field_label="fecha limite")
        valid_deliverable_id = validate_optional_deliverable_id(deliverable_id)
        now = self._now()

        with self._db.transaction() as connection:
            plan = self._payments.get_plan(connection, contract.id)
            if plan is None:
                raise ConflictError(
                    PAYMENT_PLAN_REQUIRED_MESSAGE, code=PAYMENT_PLAN_REQUIRED_CODE
                )
            if valid_deliverable_id is not None:
                if (
                    self._deliverables.get(connection, contract.id, valid_deliverable_id)
                    is None
                ):
                    raise ValidationError(
                        "El entregable indicado no pertenece a este contrato."
                    )
            current = self._payments.list_installments(connection, contract.id)
            if sum(item.amount_cents for item in current) + amount_cents > plan.total_amount_cents:
                raise ConflictError(
                    PAYMENT_EXCEEDS_TOTAL_MESSAGE, code=PAYMENT_EXCEEDS_TOTAL_CODE
                )
            number = self._payments.next_installment_number(connection, contract.id)
            installment = PaymentInstallment(
                id=uuid4().hex,
                contract_id=contract.id,
                installment_number=number,
                kind=parsed_kind,
                title=valid_title,
                amount_cents=amount_cents,
                due_date=valid_due_date,
                deliverable_id=valid_deliverable_id,
                status=InstallmentStatus.PENDING,
                payment_reference=None,
                payment_method=None,
                paid_at_date=None,
                report_note=None,
                reported_by=None,
                reported_at=None,
                confirmation_note=None,
                confirmed_by=None,
                confirmed_at=None,
                last_rejection_reason=None,
                last_rejected_by=None,
                last_rejected_at=None,
                created_by=auth.user.id,
                created_at=now,
                updated_at=now,
            )
            self._payments.add_installment(connection, installment)
            self._audit.append(
                connection,
                occurred_at=now,
                action=PaymentAuditAction.INSTALLMENT_CREATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_installment",
                object_id=installment.id,
                metadata={
                    "contract_id": contract.id,
                    "kind": installment.kind.value,
                    "amount_cents": installment.amount_cents,
                },
            )
        return installment.public_dict(today=now.date())

    def update_installment(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        installment_id: str,
        *,
        kind: object = UNSET,
        title: object = UNSET,
        amount: object = UNSET,
        due_date: object = UNSET,
        deliverable_id: object = UNSET,
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_payments(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.CLIENT}),
                permission="payments:manage",
                contract_id=contract.id,
            )
        self._ensure_open(contract)
        if (
            kind is UNSET
            and title is UNSET
            and amount is UNSET
            and due_date is UNSET
            and deliverable_id is UNSET
        ):
            raise ValidationError("Debe indicar al menos un campo a modificar.")

        now = self._now()
        with self._db.transaction() as connection:
            plan = self._payments.get_plan(connection, contract.id)
            if plan is None:
                raise ConflictError(
                    PAYMENT_PLAN_REQUIRED_MESSAGE, code=PAYMENT_PLAN_REQUIRED_CODE
                )
            existing = self._payments.get_installment(
                connection, contract.id, installment_id
            )
            if existing is None:
                raise NotFoundError("La cuota o anticipo indicado no existe.")
            if existing.status is not InstallmentStatus.PENDING:
                raise ConflictError(
                    INSTALLMENT_NOT_PENDING_MESSAGE, code=INSTALLMENT_NOT_PENDING_CODE
                )

            new_kind = (
                parse_installment_kind(kind) if kind is not UNSET else existing.kind
            )
            new_title = (
                validate_installment_title(title)
                if title is not UNSET
                else existing.title
            )
            new_amount = (
                parse_amount_to_cents(amount)
                if amount is not UNSET
                else existing.amount_cents
            )
            new_due = (
                validate_optional_date(due_date, field_label="fecha limite")
                if due_date is not UNSET
                else existing.due_date
            )
            new_deliverable = (
                validate_optional_deliverable_id(deliverable_id)
                if deliverable_id is not UNSET
                else existing.deliverable_id
            )
            if new_deliverable is not None:
                if (
                    self._deliverables.get(connection, contract.id, new_deliverable)
                    is None
                ):
                    raise ValidationError(
                        "El entregable indicado no pertenece a este contrato."
                    )

            others_sum = sum(
                item.amount_cents
                for item in self._payments.list_installments(connection, contract.id)
                if item.id != existing.id
            )
            if others_sum + new_amount > plan.total_amount_cents:
                raise ConflictError(
                    PAYMENT_EXCEEDS_TOTAL_MESSAGE, code=PAYMENT_EXCEEDS_TOTAL_CODE
                )

            updated_rows = self._payments.update_pending_installment(
                connection,
                existing.id,
                kind=new_kind,
                title=new_title,
                amount_cents=new_amount,
                due_date=new_due,
                deliverable_id=new_deliverable,
                updated_at=now,
            )
            if updated_rows != 1:
                raise ConflictError(
                    INSTALLMENT_NOT_PENDING_MESSAGE, code=INSTALLMENT_NOT_PENDING_CODE
                )
            self._audit.append(
                connection,
                occurred_at=now,
                action=PaymentAuditAction.INSTALLMENT_UPDATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_installment",
                object_id=existing.id,
                metadata={"contract_id": contract.id, "amount_cents": new_amount},
            )
            refreshed = self._payments.get_installment(
                connection, contract.id, existing.id
            )
        assert refreshed is not None
        return refreshed.public_dict(today=now.date())

    def delete_installment(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        installment_id: str,
    ) -> None:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_payments(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.CLIENT}),
                permission="payments:manage",
                contract_id=contract.id,
            )
        self._ensure_open(contract)
        now = self._now()
        with self._db.transaction() as connection:
            existing = self._payments.get_installment(
                connection, contract.id, installment_id
            )
            if existing is None:
                raise NotFoundError("La cuota o anticipo indicado no existe.")
            if existing.status is not InstallmentStatus.PENDING:
                raise ConflictError(
                    INSTALLMENT_NOT_PENDING_MESSAGE, code=INSTALLMENT_NOT_PENDING_CODE
                )
            deleted_rows = self._payments.delete_pending_installment(
                connection, contract.id, existing.id
            )
            if deleted_rows != 1:
                raise ConflictError(
                    INSTALLMENT_NOT_PENDING_MESSAGE, code=INSTALLMENT_NOT_PENDING_CODE
                )
            self._audit.append(
                connection,
                occurred_at=now,
                action=PaymentAuditAction.INSTALLMENT_DELETE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_installment",
                object_id=existing.id,
                metadata={"contract_id": contract.id},
            )

    def report_installment(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        installment_id: str,
        *,
        payment_reference: object,
        payment_method: object,
        paid_at_date: object,
        note: object = None,
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_report_payment(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.CLIENT}),
                permission="payments:report",
                contract_id=contract.id,
            )
        self._ensure_open(contract)

        valid_ref = validate_payment_reference(payment_reference)
        valid_method = parse_payment_method(payment_method)
        valid_paid_date = validate_required_date(paid_at_date)
        valid_note = validate_optional_note(note)
        now = self._now()

        with self._db.transaction() as connection:
            existing = self._payments.get_installment(
                connection, contract.id, installment_id
            )
            if existing is None:
                raise NotFoundError("La cuota o anticipo indicado no existe.")
            if existing.status is not InstallmentStatus.PENDING:
                raise ConflictError(
                    INSTALLMENT_ALREADY_REPORTED_MESSAGE,
                    code=INSTALLMENT_ALREADY_REPORTED_CODE,
                )
            updated = self._payments.report_payment(
                connection,
                existing.id,
                payment_reference=valid_ref,
                payment_method=valid_method,
                paid_at_date=valid_paid_date,
                report_note=valid_note,
                reported_by=auth.user.id,
                reported_at=now,
            )
            if updated != 1:
                raise ConflictError(
                    INSTALLMENT_ALREADY_REPORTED_MESSAGE,
                    code=INSTALLMENT_ALREADY_REPORTED_CODE,
                )
            self._audit.append(
                connection,
                occurred_at=now,
                action=PaymentAuditAction.INSTALLMENT_REPORT.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_installment",
                object_id=existing.id,
                metadata={
                    "contract_id": contract.id,
                    "method": valid_method.value,
                },
            )
            refreshed = self._payments.get_installment(
                connection, contract.id, existing.id
            )
        assert refreshed is not None
        return refreshed.public_dict(today=now.date())

    def confirm_installment(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        installment_id: str,
        *,
        action: object,
        note: object = None,
    ) -> dict[str, Any]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_confirm_payment(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._role_or_member_reason(auth, {Role.ADMIN, Role.DEVELOPER}),
                permission="payments:confirm",
                contract_id=contract.id,
            )
        self._ensure_open(contract)

        parsed_action = parse_confirmation_action(action)
        now = self._now()

        with self._db.connect() as connection:
            existing = self._payments.get_installment(
                connection, contract.id, installment_id
            )
        if existing is None:
            raise NotFoundError("La cuota o anticipo indicado no existe.")
        if existing.status is not InstallmentStatus.REPORTED:
            raise ConflictError(
                INSTALLMENT_NOT_REPORTED_MESSAGE,
                code=INSTALLMENT_NOT_REPORTED_CODE,
            )
        if existing.reported_by == auth.user.id:
            self._authorization.record_denial(
                actor_user_id=auth.user.id,
                reason="self_confirmation",
                object_type="payment_installment",
                object_id=existing.id,
            )
            raise ForbiddenError(
                SELF_CONFIRMATION_MESSAGE, code=SELF_CONFIRMATION_CODE
            )

        with self._db.transaction() as connection:
            if parsed_action is ConfirmationAction.CONFIRM:
                valid_note = validate_optional_note(note)
                updated = self._payments.confirm_payment(
                    connection,
                    existing.id,
                    confirmation_note=valid_note,
                    confirmed_by=auth.user.id,
                    confirmed_at=now,
                )
                audit_action = PaymentAuditAction.INSTALLMENT_CONFIRM.value
            else:
                reason = validate_rejection_note(note)
                updated = self._payments.reject_payment_report(
                    connection,
                    existing.id,
                    reason=reason,
                    rejected_by=auth.user.id,
                    rejected_at=now,
                )
                audit_action = PaymentAuditAction.INSTALLMENT_REJECT.value

            if updated != 1:
                raise ConflictError(
                    INSTALLMENT_NOT_REPORTED_MESSAGE,
                    code=INSTALLMENT_NOT_REPORTED_CODE,
                )
            self._audit.append(
                connection,
                occurred_at=now,
                action=audit_action,
                result="success",
                actor_user_id=auth.user.id,
                object_type="payment_installment",
                object_id=existing.id,
                metadata={"contract_id": contract.id, "action": parsed_action.value},
            )
            refreshed = self._payments.get_installment(
                connection, contract.id, existing.id
            )
        assert refreshed is not None
        return refreshed.public_dict(today=now.date())

    # -- helpers ------------------------------------------------------------

    def _load_contract(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> tuple[Contract, bool]:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato indicado no existe.")
            is_member = self._contracts.is_member(
                connection, contract.id, auth.user.id
            )
        return contract, is_member

    def _ensure_open(self, contract: Contract) -> None:
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)

    def _role_or_member_reason(
        self, auth: AuthenticatedSession, allowed_roles: set[Role]
    ) -> str:
        if auth.user.role in allowed_roles:
            return ContractDenialReason.NOT_MEMBER.value
        return ContractDenialReason.ROLE_NOT_ALLOWED.value

    def _deny(
        self,
        auth: AuthenticatedSession,
        *,
        reason: str,
        permission: str,
        contract_id: str,
    ) -> None:
        self._authorization.record_denial(
            actor_user_id=auth.user.id,
            reason=reason,
            object_type="contract",
            object_id=contract_id,
            permission=permission,
        )
        raise ForbiddenError(FORBIDDEN_MESSAGE)
