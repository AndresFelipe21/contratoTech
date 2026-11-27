"""Repositorios del modulo 6 (garantias, defectos y correcciones).

Los metodos reciben una conexion abierta para que el caso de uso controle la
transaccion (escritura y bitacora en la misma unidad de trabajo).
"""

from __future__ import annotations

import sqlite3
from datetime import date

from contrato_tech.domain.identity import ConflictError, from_iso, to_iso
from contrato_tech.domain.warranties import (
    CorrectionActionType,
    DefectSeverity,
    DefectStatus,
    Warranty,
    WarrantyCorrection,
    WarrantyDefect,
    WarrantyStatus,
    deserialize_channels,
    serialize_channels,
)
from contrato_tech.infrastructure.db import INTEGRITY_ERRORS


def _warranty_from_row(row: sqlite3.Row) -> Warranty:
    return Warranty(
        id=row["id"],
        contract_id=row["contract_id"],
        contract_version_number=row["contract_version_number"],
        deliverable_id=row["deliverable_id"],
        title=row["title"],
        start_date=date.fromisoformat(row["start_date"]),
        end_date=date.fromisoformat(row["end_date"]),
        support_conditions=row["support_conditions"],
        support_channels=deserialize_channels(row["support_channels_json"]),
        response_sla_hours=row["response_sla_hours"],
        resolution_sla_hours=row["resolution_sla_hours"],
        status=WarrantyStatus(row["status"]),
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


def _defect_from_row(row: sqlite3.Row) -> WarrantyDefect:
    return WarrantyDefect(
        id=row["id"],
        warranty_id=row["warranty_id"],
        contract_id=row["contract_id"],
        deliverable_id=row["deliverable_id"],
        defect_number=row["defect_number"],
        title=row["title"],
        description=row["description"],
        severity=DefectSeverity(row["severity"]),
        status=DefectStatus(row["status"]),
        reported_by=row["reported_by"],
        reported_at=from_iso(row["reported_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


def _correction_from_row(row: sqlite3.Row) -> WarrantyCorrection:
    return WarrantyCorrection(
        id=row["id"],
        defect_id=row["defect_id"],
        correction_number=row["correction_number"],
        action_type=CorrectionActionType(row["action_type"]),
        summary=row["summary"],
        evidence_note=row["evidence_note"],
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
    )


class WarrantyRepository:
    def add(self, connection: sqlite3.Connection, warranty: Warranty) -> None:
        connection.execute(
            "INSERT INTO warranties ("
            " id, contract_id, contract_version_number, deliverable_id, title,"
            " start_date, end_date, support_conditions, support_channels_json,"
            " response_sla_hours, resolution_sla_hours, status,"
            " created_by, created_at, updated_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                warranty.id,
                warranty.contract_id,
                warranty.contract_version_number,
                warranty.deliverable_id,
                warranty.title,
                warranty.start_date.isoformat(),
                warranty.end_date.isoformat(),
                warranty.support_conditions,
                serialize_channels(warranty.support_channels),
                warranty.response_sla_hours,
                warranty.resolution_sla_hours,
                warranty.status.value,
                warranty.created_by,
                to_iso(warranty.created_at),
                to_iso(warranty.updated_at),
            ),
        )

    def get(
        self, connection: sqlite3.Connection, contract_id: str, warranty_id: str
    ) -> Warranty | None:
        row = connection.execute(
            "SELECT * FROM warranties WHERE id = ? AND contract_id = ?",
            (warranty_id, contract_id),
        ).fetchone()
        return _warranty_from_row(row) if row else None

    def list_for_contract(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> list[Warranty]:
        rows = connection.execute(
            "SELECT * FROM warranties WHERE contract_id = ? "
            "ORDER BY created_at DESC, id DESC",
            (contract_id,),
        ).fetchall()
        return [_warranty_from_row(row) for row in rows]

    def update(self, connection: sqlite3.Connection, warranty: Warranty) -> None:
        connection.execute(
            "UPDATE warranties SET title = ?, start_date = ?, end_date = ?,"
            " support_conditions = ?, support_channels_json = ?,"
            " response_sla_hours = ?, resolution_sla_hours = ?,"
            " status = ?, updated_at = ? "
            "WHERE id = ? AND contract_id = ?",
            (
                warranty.title,
                warranty.start_date.isoformat(),
                warranty.end_date.isoformat(),
                warranty.support_conditions,
                serialize_channels(warranty.support_channels),
                warranty.response_sla_hours,
                warranty.resolution_sla_hours,
                warranty.status.value,
                to_iso(warranty.updated_at),
                warranty.id,
                warranty.contract_id,
            ),
        )


class DefectRepository:
    def next_number(self, connection: sqlite3.Connection, warranty_id: str) -> int:
        row = connection.execute(
            "SELECT COALESCE(MAX(defect_number), 0) AS current_max "
            "FROM warranty_defects WHERE warranty_id = ?",
            (warranty_id,),
        ).fetchone()
        return int(row["current_max"]) + 1

    def add(self, connection: sqlite3.Connection, defect: WarrantyDefect) -> None:
        try:
            connection.execute(
                "INSERT INTO warranty_defects ("
                " id, warranty_id, contract_id, deliverable_id, defect_number,"
                " title, description, severity, status, reported_by, reported_at, updated_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    defect.id,
                    defect.warranty_id,
                    defect.contract_id,
                    defect.deliverable_id,
                    defect.defect_number,
                    defect.title,
                    defect.description,
                    defect.severity.value,
                    defect.status.value,
                    defect.reported_by,
                    to_iso(defect.reported_at),
                    to_iso(defect.updated_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError("Ya existe un defecto con ese numero en la garantia.") from exc

    def get(
        self,
        connection: sqlite3.Connection,
        contract_id: str,
        warranty_id: str,
        defect_id: str,
    ) -> WarrantyDefect | None:
        row = connection.execute(
            "SELECT * FROM warranty_defects "
            "WHERE id = ? AND warranty_id = ? AND contract_id = ?",
            (defect_id, warranty_id, contract_id),
        ).fetchone()
        return _defect_from_row(row) if row else None

    def list_for_warranty(
        self, connection: sqlite3.Connection, contract_id: str, warranty_id: str
    ) -> list[WarrantyDefect]:
        rows = connection.execute(
            "SELECT * FROM warranty_defects "
            "WHERE warranty_id = ? AND contract_id = ? "
            "ORDER BY defect_number DESC, id DESC",
            (warranty_id, contract_id),
        ).fetchall()
        return [_defect_from_row(row) for row in rows]

    def update_status(
        self,
        connection: sqlite3.Connection,
        *,
        defect_id: str,
        status: DefectStatus,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE warranty_defects SET status = ?, updated_at = ? WHERE id = ?",
            (status.value, to_iso(updated_at), defect_id),
        )


class CorrectionRepository:
    def next_number(self, connection: sqlite3.Connection, defect_id: str) -> int:
        row = connection.execute(
            "SELECT COALESCE(MAX(correction_number), 0) AS current_max "
            "FROM warranty_corrections WHERE defect_id = ?",
            (defect_id,),
        ).fetchone()
        return int(row["current_max"]) + 1

    def add(self, connection: sqlite3.Connection, correction: WarrantyCorrection) -> None:
        try:
            connection.execute(
                "INSERT INTO warranty_corrections ("
                " id, defect_id, correction_number, action_type, summary,"
                " evidence_note, created_by, created_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    correction.id,
                    correction.defect_id,
                    correction.correction_number,
                    correction.action_type.value,
                    correction.summary,
                    correction.evidence_note,
                    correction.created_by,
                    to_iso(correction.created_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError("Ya existe una correccion con ese numero para el defecto.") from exc

    def list_for_defect(
        self, connection: sqlite3.Connection, defect_id: str
    ) -> list[WarrantyCorrection]:
        rows = connection.execute(
            "SELECT * FROM warranty_corrections WHERE defect_id = ? "
            "ORDER BY correction_number ASC, id ASC",
            (defect_id,),
        ).fetchall()
        return [_correction_from_row(row) for row in rows]

    def latest_fix_submission(
        self, connection: sqlite3.Connection, defect_id: str
    ) -> WarrantyCorrection | None:
        row = connection.execute(
            "SELECT * FROM warranty_corrections "
            "WHERE defect_id = ? AND action_type = 'fix_submitted' "
            "ORDER BY correction_number DESC LIMIT 1",
            (defect_id,),
        ).fetchone()
        return _correction_from_row(row) if row else None
