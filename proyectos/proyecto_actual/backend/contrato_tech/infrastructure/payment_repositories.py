"""Repositorios SQLite / PostgreSQL del modulo 5 (pagos contractuales)."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

from contrato_tech.domain.identity import ConflictError, from_iso, to_iso
from contrato_tech.domain.payments import (
    Currency,
    InstallmentKind,
    InstallmentStatus,
    PaymentInstallment,
    PaymentMethod,
    PaymentPlan,
)
from contrato_tech.infrastructure.db import INTEGRITY_ERRORS, acquire_advisory_lock


def _plan_from_row(row: Any) -> PaymentPlan:
    return PaymentPlan(
        contract_id=row["contract_id"],
        total_amount_cents=int(row["total_amount_cents"]),
        currency=Currency(row["currency"]),
        payment_terms=row["payment_terms"],
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


def _installment_from_row(row: Any) -> PaymentInstallment:
    return PaymentInstallment(
        id=row["id"],
        contract_id=row["contract_id"],
        installment_number=int(row["installment_number"]),
        kind=InstallmentKind(row["kind"]),
        title=row["title"],
        amount_cents=int(row["amount_cents"]),
        due_date=date.fromisoformat(row["due_date"]) if row["due_date"] else None,
        deliverable_id=row["deliverable_id"],
        status=InstallmentStatus(row["status"]),
        payment_reference=row["payment_reference"],
        payment_method=(
            PaymentMethod(row["payment_method"]) if row["payment_method"] else None
        ),
        paid_at_date=(
            date.fromisoformat(row["paid_at_date"]) if row["paid_at_date"] else None
        ),
        report_note=row["report_note"],
        reported_by=row["reported_by"],
        reported_at=from_iso(row["reported_at"]) if row["reported_at"] else None,
        confirmation_note=row["confirmation_note"],
        confirmed_by=row["confirmed_by"],
        confirmed_at=from_iso(row["confirmed_at"]) if row["confirmed_at"] else None,
        last_rejection_reason=row["last_rejection_reason"],
        last_rejected_by=row["last_rejected_by"],
        last_rejected_at=(
            from_iso(row["last_rejected_at"]) if row["last_rejected_at"] else None
        ),
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


class PaymentRepository:
    def get_plan(self, connection: Any, contract_id: str) -> PaymentPlan | None:
        row = connection.execute(
            "SELECT * FROM payment_plans WHERE contract_id = ?",
            (contract_id,),
        ).fetchone()
        return _plan_from_row(row) if row else None

    def upsert_plan(self, connection: Any, plan: PaymentPlan) -> PaymentPlan:
        acquire_advisory_lock(connection, f"payment_plan_{plan.contract_id}")
        existing = self.get_plan(connection, plan.contract_id)
        if existing is None:
            connection.execute(
                "INSERT INTO payment_plans ("
                " contract_id, total_amount_cents, currency, payment_terms,"
                " created_by, created_at, updated_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    plan.contract_id,
                    plan.total_amount_cents,
                    plan.currency.value,
                    plan.payment_terms,
                    plan.created_by,
                    to_iso(plan.created_at),
                    to_iso(plan.updated_at),
                ),
            )
            return plan
        connection.execute(
            "UPDATE payment_plans SET total_amount_cents = ?, currency = ?,"
            " payment_terms = ?, updated_at = ? WHERE contract_id = ?",
            (
                plan.total_amount_cents,
                plan.currency.value,
                plan.payment_terms,
                to_iso(plan.updated_at),
                plan.contract_id,
            ),
        )
        return PaymentPlan(
            contract_id=existing.contract_id,
            total_amount_cents=plan.total_amount_cents,
            currency=plan.currency,
            payment_terms=plan.payment_terms,
            created_by=existing.created_by,
            created_at=existing.created_at,
            updated_at=plan.updated_at,
        )

    def list_installments(
        self, connection: Any, contract_id: str
    ) -> list[PaymentInstallment]:
        rows = connection.execute(
            "SELECT * FROM payment_installments WHERE contract_id = ?"
            " ORDER BY installment_number",
            (contract_id,),
        ).fetchall()
        return [_installment_from_row(row) for row in rows]

    def get_installment(
        self, connection: Any, contract_id: str, installment_id: str
    ) -> PaymentInstallment | None:
        row = connection.execute(
            "SELECT * FROM payment_installments WHERE id = ? AND contract_id = ?",
            (installment_id, contract_id),
        ).fetchone()
        return _installment_from_row(row) if row else None

    def next_installment_number(self, connection: Any, contract_id: str) -> int:
        acquire_advisory_lock(connection, f"payment_installment_{contract_id}")
        row = connection.execute(
            "SELECT COALESCE(MAX(installment_number), 0) AS max_num"
            " FROM payment_installments WHERE contract_id = ?",
            (contract_id,),
        ).fetchone()
        return int(row["max_num"]) + 1

    def add_installment(
        self, connection: Any, installment: PaymentInstallment
    ) -> None:
        try:
            connection.execute(
                "INSERT INTO payment_installments ("
                " id, contract_id, installment_number, kind, title, amount_cents,"
                " due_date, deliverable_id, status, created_by, created_at, updated_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    installment.id,
                    installment.contract_id,
                    installment.installment_number,
                    installment.kind.value,
                    installment.title,
                    installment.amount_cents,
                    installment.due_date.isoformat() if installment.due_date else None,
                    installment.deliverable_id,
                    installment.status.value,
                    installment.created_by,
                    to_iso(installment.created_at),
                    to_iso(installment.updated_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "No se pudo registrar la cuota por conflicto de numeracion."
            ) from exc

    def update_pending_installment(
        self,
        connection: Any,
        installment_id: str,
        *,
        kind: InstallmentKind,
        title: str,
        amount_cents: int,
        due_date: date | None,
        deliverable_id: str | None,
        updated_at: datetime,
    ) -> int:
        cursor = connection.execute(
            "UPDATE payment_installments"
            " SET kind = ?, title = ?, amount_cents = ?, due_date = ?,"
            " deliverable_id = ?, updated_at = ?"
            " WHERE id = ? AND status = 'pending'",
            (
                kind.value,
                title,
                amount_cents,
                due_date.isoformat() if due_date else None,
                deliverable_id,
                to_iso(updated_at),
                installment_id,
            ),
        )
        return cursor.rowcount or 0

    def delete_pending_installment(
        self, connection: Any, contract_id: str, installment_id: str
    ) -> int:
        cursor = connection.execute(
            "DELETE FROM payment_installments"
            " WHERE id = ? AND contract_id = ? AND status = 'pending'",
            (installment_id, contract_id),
        )
        return cursor.rowcount or 0

    def report_payment(
        self,
        connection: Any,
        installment_id: str,
        *,
        payment_reference: str,
        payment_method: PaymentMethod,
        paid_at_date: date,
        report_note: str | None,
        reported_by: str,
        reported_at: datetime,
    ) -> int:
        cursor = connection.execute(
            "UPDATE payment_installments"
            " SET status = 'reported', payment_reference = ?, payment_method = ?,"
            " paid_at_date = ?, report_note = ?, reported_by = ?, reported_at = ?,"
            " updated_at = ?"
            " WHERE id = ? AND status = 'pending'",
            (
                payment_reference,
                payment_method.value,
                paid_at_date.isoformat(),
                report_note,
                reported_by,
                to_iso(reported_at),
                to_iso(reported_at),
                installment_id,
            ),
        )
        return cursor.rowcount or 0

    def confirm_payment(
        self,
        connection: Any,
        installment_id: str,
        *,
        confirmation_note: str | None,
        confirmed_by: str,
        confirmed_at: datetime,
    ) -> int:
        cursor = connection.execute(
            "UPDATE payment_installments"
            " SET status = 'confirmed', confirmation_note = ?, confirmed_by = ?,"
            " confirmed_at = ?, updated_at = ?"
            " WHERE id = ? AND status = 'reported'",
            (
                confirmation_note,
                confirmed_by,
                to_iso(confirmed_at),
                to_iso(confirmed_at),
                installment_id,
            ),
        )
        return cursor.rowcount or 0

    def reject_payment_report(
        self,
        connection: Any,
        installment_id: str,
        *,
        reason: str,
        rejected_by: str,
        rejected_at: datetime,
    ) -> int:
        cursor = connection.execute(
            "UPDATE payment_installments"
            " SET status = 'pending', last_rejection_reason = ?,"
            " last_rejected_by = ?, last_rejected_at = ?, updated_at = ?"
            " WHERE id = ? AND status = 'reported'",
            (
                reason,
                rejected_by,
                to_iso(rejected_at),
                to_iso(rejected_at),
                installment_id,
            ),
        )
        return cursor.rowcount or 0
