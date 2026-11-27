"""Repositorios SQLite del modulo 2 (expediente y versiones).

Los metodos reciben una conexion abierta para que el caso de uso controle la
transaccion (escritura y bitacora en la misma unidad de trabajo).
"""

from __future__ import annotations

import json
import sqlite3
from typing import Any, Sequence

from contrato_tech.domain.contracts import (
    Contract,
    ContractStatus,
    ContractVersion,
    Member,
    MemberRole,
    Party,
    PartyType,
    VersionEventType,
    deserialize_content,
)
from contrato_tech.domain.identity import ConflictError, from_iso, to_iso
from contrato_tech.infrastructure.db import INTEGRITY_ERRORS, acquire_advisory_lock


def _contract_from_row(row: sqlite3.Row) -> Contract:
    return Contract(
        id=row["id"],
        code=row["code"],
        title=row["title"],
        status=ContractStatus(row["status"]),
        current_version_number=row["current_version_number"],
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


def _party_from_row(row: sqlite3.Row) -> Party:
    return Party(
        id=row["id"],
        party_type=PartyType(row["party_type"]),
        legal_name=row["legal_name"],
        tax_id=row["tax_id"],
        representative=row["representative"],
        email=row["email"],
        user_id=row["user_id"],
    )


def _version_from_row(row: sqlite3.Row) -> ContractVersion:
    return ContractVersion(
        id=row["id"],
        contract_id=row["contract_id"],
        version_number=row["version_number"],
        title=row["title"],
        scope_summary=row["scope_summary"],
        content=deserialize_content(row["content_json"]),
        change_reason=row["change_reason"],
        created_by=row["created_by"],
        created_at=from_iso(row["created_at"]),
    )


class ContractRepository:
    def add(self, connection: sqlite3.Connection, contract: Contract) -> None:
        try:
            connection.execute(
                "INSERT INTO contracts ("
                " id, code, title, status, current_version_number,"
                " created_by, created_at, updated_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    contract.id,
                    contract.code,
                    contract.title,
                    contract.status.value,
                    contract.current_version_number,
                    contract.created_by,
                    to_iso(contract.created_at),
                    to_iso(contract.updated_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError("Ya existe un contrato con ese codigo.") from exc

    def get(self, connection: sqlite3.Connection, contract_id: str) -> Contract | None:
        row = connection.execute(
            "SELECT * FROM contracts WHERE id = ?", (contract_id,)
        ).fetchone()
        return _contract_from_row(row) if row else None

    def last_code_for_year(
        self, connection: sqlite3.Connection, year: int
    ) -> str | None:
        acquire_advisory_lock(connection, f"contract_code_{year}")
        row = connection.execute(
            "SELECT code FROM contracts WHERE code LIKE ? ORDER BY code DESC LIMIT 1",
            (f"CT-{year:04d}-%",),
        ).fetchone()
        return row["code"] if row else None

    def list_accessible(
        self,
        connection: sqlite3.Connection,
        *,
        user_id: str,
        include_all: bool,
        limit: int,
        offset: int,
    ) -> list[Contract]:
        if include_all:
            rows = connection.execute(
                "SELECT * FROM contracts ORDER BY created_at DESC, code DESC"
                " LIMIT ? OFFSET ?",
                (limit, offset),
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT c.* FROM contracts c"
                " JOIN contract_members m ON m.contract_id = c.id"
                " WHERE m.user_id = ?"
                " ORDER BY c.created_at DESC, c.code DESC LIMIT ? OFFSET ?",
                (user_id, limit, offset),
            ).fetchall()
        return [_contract_from_row(row) for row in rows]

    def count_accessible(
        self,
        connection: sqlite3.Connection,
        *,
        user_id: str,
        include_all: bool,
    ) -> int:
        if include_all:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM contracts"
            ).fetchone()
        else:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM contracts c"
                " JOIN contract_members m ON m.contract_id = c.id"
                " WHERE m.user_id = ?",
                (user_id,),
            ).fetchone()
        return int(row["total"])

    def update_metadata(
        self,
        connection: sqlite3.Connection,
        contract_id: str,
        *,
        title: str,
        status: ContractStatus,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE contracts SET title = ?, status = ?, updated_at = ? WHERE id = ?",
            (title, status.value, to_iso(updated_at), contract_id),
        )

    def has_deliverables(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> bool:
        row = connection.execute(
            "SELECT 1 FROM deliverables WHERE contract_id = ? LIMIT 1",
            (contract_id,),
        ).fetchone()
        return row is not None

    def delete_draft(self, connection: sqlite3.Connection, contract_id: str) -> None:
        connection.execute(
            "DELETE FROM contract_signatures WHERE contract_id = ?",
            (contract_id,),
        )
        connection.execute(
            "DELETE FROM contract_version_events WHERE contract_id = ?",
            (contract_id,),
        )
        connection.execute(
            "DELETE FROM contract_versions WHERE contract_id = ?",
            (contract_id,),
        )
        connection.execute(
            "DELETE FROM contract_members WHERE contract_id = ?",
            (contract_id,),
        )
        connection.execute(
            "DELETE FROM contract_parties WHERE contract_id = ?",
            (contract_id,),
        )
        connection.execute(
            "DELETE FROM contracts WHERE id = ? AND status = 'draft'",
            (contract_id,),
        )

    def set_current_version(
        self,
        connection: sqlite3.Connection,
        contract_id: str,
        *,
        version_number: int,
        status: ContractStatus,
        updated_at,
        expected_version_number: int,
    ) -> None:
        """Actualiza la version vigente con control optimista (VP2-01).

        Solo actualiza si la version vigente sigue siendo la leida por el caso
        de uso. Si otra activacion gano la carrera, se responde 409.
        """
        cursor = connection.execute(
            "UPDATE contracts SET current_version_number = ?, status = ?,"
            " updated_at = ? WHERE id = ? AND current_version_number = ?",
            (
                version_number,
                status.value,
                to_iso(updated_at),
                contract_id,
                expected_version_number,
            ),
        )
        if cursor.rowcount != 1:
            raise ConflictError(
                "La version activa cambio durante la operacion. Recargue e intente de nuevo.",
                code="activation_conflict",
            )

    # -- partes -------------------------------------------------------------

    def add_parties(
        self,
        connection: sqlite3.Connection,
        contract_id: str,
        parties: Sequence[dict[str, Any]],
        *,
        ids: Sequence[str],
        created_at,
    ) -> None:
        try:
            connection.executemany(
                "INSERT INTO contract_parties ("
                " id, contract_id, party_type, legal_name, tax_id,"
                " representative, email, user_id, created_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    (
                        party_id,
                        contract_id,
                        party["party_type"].value,
                        party["legal_name"],
                        party["tax_id"],
                        party["representative"],
                        party["email"],
                        party["user_id"],
                        to_iso(created_at),
                    )
                    for party_id, party in zip(ids, parties)
                ],
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "No se admiten partes duplicadas en el contrato."
            ) from exc

    def parties(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> list[Party]:
        rows = connection.execute(
            "SELECT * FROM contract_parties WHERE contract_id = ?"
            " ORDER BY party_type, legal_name",
            (contract_id,),
        ).fetchall()
        return [_party_from_row(row) for row in rows]

    # -- miembros -----------------------------------------------------------

    def add_members(
        self,
        connection: sqlite3.Connection,
        contract_id: str,
        members: Sequence[dict[str, Any]],
        *,
        created_at,
    ) -> None:
        try:
            connection.executemany(
                "INSERT INTO contract_members ("
                " contract_id, user_id, member_role, created_at"
                ") VALUES (?, ?, ?, ?)",
                [
                    (
                        contract_id,
                        member["user_id"],
                        member["member_role"].value,
                        to_iso(created_at),
                    )
                    for member in members
                ],
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "Alguno de los miembros indicados no existe o esta duplicado."
            ) from exc

    def members(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> list[Member]:
        rows = connection.execute(
            "SELECT user_id, member_role FROM contract_members"
            " WHERE contract_id = ? ORDER BY member_role, user_id",
            (contract_id,),
        ).fetchall()
        return [
            Member(user_id=row["user_id"], member_role=MemberRole(row["member_role"]))
            for row in rows
        ]

    def is_member(
        self, connection: sqlite3.Connection, contract_id: str, user_id: str
    ) -> bool:
        row = connection.execute(
            "SELECT 1 AS present FROM contract_members"
            " WHERE contract_id = ? AND user_id = ?",
            (contract_id, user_id),
        ).fetchone()
        return row is not None

    def member_role(
        self, connection: sqlite3.Connection, contract_id: str, user_id: str
    ) -> MemberRole | None:
        row = connection.execute(
            "SELECT member_role FROM contract_members"
            " WHERE contract_id = ? AND user_id = ?",
            (contract_id, user_id),
        ).fetchone()
        return MemberRole(row["member_role"]) if row else None


class ContractVersionRepository:
    def add(self, connection: sqlite3.Connection, version: ContractVersion) -> None:
        try:
            connection.execute(
                "INSERT INTO contract_versions ("
                " id, contract_id, version_number, title, scope_summary,"
                " content_json, change_reason, created_by, created_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    version.id,
                    version.contract_id,
                    version.version_number,
                    version.title,
                    version.scope_summary,
                    json.dumps(
                        dict(version.content),
                        sort_keys=True,
                        separators=(",", ":"),
                        ensure_ascii=False,
                    ),
                    version.change_reason,
                    version.created_by,
                    to_iso(version.created_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError(
                "Ya existe esa version para el contrato."
            ) from exc

    def get(
        self, connection: sqlite3.Connection, contract_id: str, version_number: int
    ) -> ContractVersion | None:
        row = connection.execute(
            "SELECT * FROM contract_versions"
            " WHERE contract_id = ? AND version_number = ?",
            (contract_id, version_number),
        ).fetchone()
        return _version_from_row(row) if row else None

    def list_for_contract(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> list[ContractVersion]:
        rows = connection.execute(
            "SELECT * FROM contract_versions WHERE contract_id = ?"
            " ORDER BY version_number",
            (contract_id,),
        ).fetchall()
        return [_version_from_row(row) for row in rows]

    def latest(
        self, connection: sqlite3.Connection, contract_id: str
    ) -> ContractVersion | None:
        row = connection.execute(
            "SELECT * FROM contract_versions WHERE contract_id = ?"
            " ORDER BY version_number DESC LIMIT 1",
            (contract_id,),
        ).fetchone()
        return _version_from_row(row) if row else None

    def add_event(
        self,
        connection: sqlite3.Connection,
        *,
        contract_id: str,
        version_number: int,
        event_type: VersionEventType,
        actor_user_id: str,
        occurred_at,
    ) -> None:
        connection.execute(
            "INSERT INTO contract_version_events ("
            " contract_id, version_number, event_type, actor_user_id, occurred_at"
            ") VALUES (?, ?, ?, ?, ?)",
            (
                contract_id,
                version_number,
                event_type.value,
                actor_user_id,
                to_iso(occurred_at),
            ),
        )
