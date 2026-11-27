"""Repositorios SQLite del modulo 3 (entregables y aceptacion).

Los metodos reciben una conexion abierta para que el caso de uso controle la
transaccion (escritura y bitacora en la misma unidad de trabajo).
"""

from __future__ import annotations

import sqlite3
from datetime import date

from contrato_tech.domain.deliverables import (
    Decision,
    Deliverable,
    DeliverableDecision,
    DeliverableStatus,
    Submission,
    SubmissionStatus,
    deserialize_criteria,
    serialize_criteria,
)
from contrato_tech.domain.identity import ConflictError, from_iso, to_iso
from contrato_tech.infrastructure.db import INTEGRITY_ERRORS


def _deliverable_from_row(row: sqlite3.Row) -> Deliverable:
    due_date = date.fromisoformat(row["due_date"]) if row["due_date"] else None
    return Deliverable(
        id=row["id"],
        contract_id=row["contract_id"],
        contract_version_number=row["contract_version_number"],
        title=row["title"],
        description=row["description"],
        acceptance_criteria=deserialize_criteria(row["acceptance_criteria_json"]),
        due_date=due_date,
        status=DeliverableStatus(row["status"]),
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


def _submission_from_row(row: sqlite3.Row) -> Submission:
    return Submission(
        id=row["id"],
        deliverable_id=row["deliverable_id"],
        submission_number=row["submission_number"],
        submitted_by=row["submitted_by"],
        submitted_at=from_iso(row["submitted_at"]),
        evidence_note=row["evidence_note"],
        status=SubmissionStatus(row["status"]),
    )


def _decision_from_row(row: sqlite3.Row) -> DeliverableDecision:
    return DeliverableDecision(
        id=row["id"],
        submission_id=row["submission_id"],
        decision=Decision(row["decision"]),
        observations=row["observations"],
        decided_by=row["decided_by"],
        decided_at=from_iso(row["decided_at"]),
    )


class DeliverableRepository:
    def add(self, connection: sqlite3.Connection, deliverable: Deliverable) -> None:
        connection.execute(
            "INSERT INTO deliverables ("
            " id, contract_id, contract_version_number, title, description,"
            " acceptance_criteria_json, due_date, status, created_by,"
            " created_at, updated_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                deliverable.id,
                deliverable.contract_id,
                deliverable.contract_version_number,
                deliverable.title,
                deliverable.description,
                _criteria_json(deliverable),
                deliverable.due_date.isoformat() if deliverable.due_date else None,
                deliverable.status.value,
                deliverable.created_by,
                to_iso(deliverable.created_at),
                to_iso(deliverable.updated_at),
            ),
        )

    def get(
        self, connection: sqlite3.Connection, contract_id: str, deliverable_id: str
    ) -> Deliverable | None:
        """Busqueda acotada al contrato: evita acceso cruzado entre expedientes."""
        row = connection.execute(
            "SELECT * FROM deliverables WHERE id = ? AND contract_id = ?",
            (deliverable_id, contract_id),
        ).fetchone()
        return _deliverable_from_row(row) if row else None

    def list_for_contract(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> list[Deliverable]:
        rows = connection.execute(
            "SELECT * FROM deliverables WHERE contract_id = ?"
            " ORDER BY created_at, title",
            (contract_id,),
        ).fetchall()
        return [_deliverable_from_row(row) for row in rows]

    def update_pending(
        self,
        connection: sqlite3.Connection,
        deliverable_id: str,
        *,
        title: str,
        description: str,
        acceptance_criteria: tuple[str, ...],
        due_date: date | None,
        updated_at,
    ) -> None:
        cursor = connection.execute(
            "UPDATE deliverables SET title = ?, description = ?,"
            " acceptance_criteria_json = ?, due_date = ?, updated_at = ?"
            " WHERE id = ? AND status = 'pending'",
            (
                title,
                description,
                _criteria_json_values(acceptance_criteria),
                due_date.isoformat() if due_date else None,
                to_iso(updated_at),
                deliverable_id,
            ),
        )
        if cursor.rowcount != 1:
            raise ConflictError(
                "El entregable dejo de estar pendiente durante la operacion.",
                code="deliverable_not_pending",
            )

    def set_status(
        self,
        connection: sqlite3.Connection,
        deliverable_id: str,
        *,
        status: DeliverableStatus,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE deliverables SET status = ?, updated_at = ? WHERE id = ?",
            (status.value, to_iso(updated_at), deliverable_id),
        )

    def mark_submitted(
        self, connection: sqlite3.Connection, deliverable_id: str, *, updated_at
    ) -> None:
        """Transicion optimista a `submitted` (solo desde pending o rejected)."""
        cursor = connection.execute(
            "UPDATE deliverables SET status = 'submitted', updated_at = ?"
            " WHERE id = ? AND status IN ('pending', 'rejected')",
            (to_iso(updated_at), deliverable_id),
        )
        if cursor.rowcount != 1:
            raise ConflictError(
                "El entregable ya tiene un envio pendiente de decision.",
                code="deliverable_awaiting_decision",
            )


class SubmissionRepository:
    def add(self, connection: sqlite3.Connection, submission: Submission) -> None:
        try:
            connection.execute(
                "INSERT INTO deliverable_submissions ("
                " id, deliverable_id, submission_number, submitted_by,"
                " submitted_at, evidence_note, status"
                ") VALUES (?, ?, ?, ?, ?, ?, ?)",
                (
                    submission.id,
                    submission.deliverable_id,
                    submission.submission_number,
                    submission.submitted_by,
                    to_iso(submission.submitted_at),
                    submission.evidence_note,
                    submission.status.value,
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "Ya existe ese numero de envio para el entregable."
            ) from exc

    def get(
        self, connection: sqlite3.Connection, deliverable_id: str, submission_id: str
    ) -> Submission | None:
        row = connection.execute(
            "SELECT * FROM deliverable_submissions"
            " WHERE id = ? AND deliverable_id = ?",
            (submission_id, deliverable_id),
        ).fetchone()
        return _submission_from_row(row) if row else None

    def list_for_deliverable(
        self, connection: sqlite3.Connection, deliverable_id: str
    ) -> list[Submission]:
        rows = connection.execute(
            "SELECT * FROM deliverable_submissions WHERE deliverable_id = ?"
            " ORDER BY submission_number",
            (deliverable_id,),
        ).fetchall()
        return [_submission_from_row(row) for row in rows]

    def latest(
        self, connection: sqlite3.Connection, deliverable_id: str
    ) -> Submission | None:
        row = connection.execute(
            "SELECT * FROM deliverable_submissions WHERE deliverable_id = ?"
            " ORDER BY submission_number DESC LIMIT 1",
            (deliverable_id,),
        ).fetchone()
        return _submission_from_row(row) if row else None

    def set_status(
        self,
        connection: sqlite3.Connection,
        submission_id: str,
        *,
        status: SubmissionStatus,
    ) -> None:
        connection.execute(
            "UPDATE deliverable_submissions SET status = ? WHERE id = ?",
            (status.value, submission_id),
        )


class DecisionRepository:
    def add(
        self, connection: sqlite3.Connection, decision: DeliverableDecision
    ) -> None:
        try:
            connection.execute(
                "INSERT INTO deliverable_decisions ("
                " id, submission_id, decision, observations, decided_by, decided_at"
                ") VALUES (?, ?, ?, ?, ?, ?)",
                (
                    decision.id,
                    decision.submission_id,
                    decision.decision.value,
                    decision.observations,
                    decision.decided_by,
                    to_iso(decision.decided_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "El envio indicado ya tiene una decision registrada."
            ) from exc

    def for_submission(
        self, connection: sqlite3.Connection, submission_id: str
    ) -> DeliverableDecision | None:
        row = connection.execute(
            "SELECT * FROM deliverable_decisions WHERE submission_id = ?",
            (submission_id,),
        ).fetchone()
        return _decision_from_row(row) if row else None


def _criteria_json(deliverable: Deliverable) -> str:
    return serialize_criteria(deliverable.acceptance_criteria)


def _criteria_json_values(criteria: tuple[str, ...]) -> str:
    return serialize_criteria(criteria)
