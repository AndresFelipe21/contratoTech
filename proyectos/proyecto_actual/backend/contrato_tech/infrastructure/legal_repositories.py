"""Repositorios del modulo 4: consentimientos, firmas electronicas y PQRS."""

from __future__ import annotations

import sqlite3
from datetime import datetime
from typing import Any

from contrato_tech.domain.identity import from_iso, to_iso
from contrato_tech.domain.legal import (
    ContractSignature,
    PqrsCategory,
    PqrsStatus,
    PqrsTicket,
    UserConsent,
)


def _consent_from_row(row: Any) -> UserConsent:
    return UserConsent(
        id=row["id"],
        user_id=row["user_id"],
        policy_version=row["policy_version"],
        purpose=row["purpose"],
        accepted_at=from_iso(row["accepted_at"]),
        ip=row["ip"],
        user_agent=row["user_agent"],
    )


def _signature_from_row(row: Any) -> ContractSignature:
    return ContractSignature(
        id=row["id"],
        contract_id=row["contract_id"],
        version_number=int(row["version_number"]),
        user_id=row["user_id"],
        signer_role=row["signer_role"],
        signer_name=row["signer_name"],
        signer_email=row["signer_email"],
        signature_method=row["signature_method"],
        document_hash=row["document_hash"],
        consent_text=row["consent_text"],
        evidence_hash=row["evidence_hash"],
        ip=row["ip"],
        user_agent=row["user_agent"],
        signed_at=from_iso(row["signed_at"]),
    )


def _pqrs_from_row(row: Any) -> PqrsTicket:
    return PqrsTicket(
        id=row["id"],
        radicado=row["radicado"],
        user_id=row["user_id"],
        contract_id=row["contract_id"],
        category=PqrsCategory(row["category"]),
        subject=row["subject"],
        description=row["description"],
        status=PqrsStatus(row["status"]),
        response_text=row["response_text"],
        responded_by=row["responded_by"],
        responded_at=from_iso(row["responded_at"]) if row["responded_at"] else None,
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
    )


class ConsentRepository:
    def add(self, connection: sqlite3.Connection, consent: UserConsent) -> None:
        connection.execute(
            "INSERT INTO user_consents ("
            " id, user_id, policy_version, purpose, accepted_at, ip, user_agent"
            ") VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                consent.id,
                consent.user_id,
                consent.policy_version,
                consent.purpose,
                to_iso(consent.accepted_at),
                consent.ip,
                consent.user_agent,
            ),
        )

    def list_for_user(
        self, connection: sqlite3.Connection, user_id: str
    ) -> list[UserConsent]:
        rows = connection.execute(
            "SELECT * FROM user_consents WHERE user_id = ? ORDER BY accepted_at DESC",
            (user_id,),
        ).fetchall()
        return [_consent_from_row(row) for row in rows]


class SignatureRepository:
    def add(self, connection: sqlite3.Connection, signature: ContractSignature) -> None:
        connection.execute(
            "INSERT INTO contract_signatures ("
            " id, contract_id, version_number, user_id, signer_role, signer_name,"
            " signer_email, signature_method, document_hash, consent_text,"
            " evidence_hash, ip, user_agent, signed_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                signature.id,
                signature.contract_id,
                signature.version_number,
                signature.user_id,
                signature.signer_role,
                signature.signer_name,
                signature.signer_email,
                signature.signature_method,
                signature.document_hash,
                signature.consent_text,
                signature.evidence_hash,
                signature.ip,
                signature.user_agent,
                to_iso(signature.signed_at),
            ),
        )

    def list_for_version(
        self, connection: sqlite3.Connection, contract_id: str, version_number: int
    ) -> list[ContractSignature]:
        rows = connection.execute(
            "SELECT * FROM contract_signatures"
            " WHERE contract_id = ? AND version_number = ?"
            " ORDER BY signed_at ASC",
            (contract_id, version_number),
        ).fetchall()
        return [_signature_from_row(row) for row in rows]


class PqrsRepository:
    def add(self, connection: sqlite3.Connection, ticket: PqrsTicket) -> None:
        connection.execute(
            "INSERT INTO pqrs_tickets ("
            " id, radicado, user_id, contract_id, category, subject, description,"
            " status, response_text, responded_by, responded_at, created_at, updated_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                ticket.id,
                ticket.radicado,
                ticket.user_id,
                ticket.contract_id,
                ticket.category.value,
                ticket.subject,
                ticket.description,
                ticket.status.value,
                ticket.response_text,
                ticket.responded_by,
                to_iso(ticket.responded_at) if ticket.responded_at else None,
                to_iso(ticket.created_at),
                to_iso(ticket.updated_at),
            ),
        )

    def list_radicados_for_year(
        self, connection: sqlite3.Connection, year: int
    ) -> list[str]:
        rows = connection.execute(
            "SELECT radicado FROM pqrs_tickets WHERE radicado LIKE ?",
            (f"PQRS-{year:04d}-%",),
        ).fetchall()
        return [row["radicado"] for row in rows]

    def get_by_id(
        self, connection: sqlite3.Connection, ticket_id: str
    ) -> PqrsTicket | None:
        row = connection.execute(
            "SELECT * FROM pqrs_tickets WHERE id = ?", (ticket_id,)
        ).fetchone()
        return _pqrs_from_row(row) if row else None

    def list_tickets(
        self,
        connection: sqlite3.Connection,
        *,
        user_id: str,
        include_all: bool,
        limit: int = 100,
        offset: int = 0,
    ) -> list[PqrsTicket]:
        if include_all:
            rows = connection.execute(
                "SELECT * FROM pqrs_tickets ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (limit, offset),
            ).fetchall()
        else:
            rows = connection.execute(
                "SELECT * FROM pqrs_tickets WHERE user_id = ?"
                " ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (user_id, limit, offset),
            ).fetchall()
        return [_pqrs_from_row(row) for row in rows]

    def count_tickets(
        self, connection: sqlite3.Connection, *, user_id: str, include_all: bool
    ) -> int:
        if include_all:
            row = connection.execute("SELECT COUNT(*) AS total FROM pqrs_tickets").fetchone()
        else:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM pqrs_tickets WHERE user_id = ?",
                (user_id,),
            ).fetchone()
        return int(row["total"])

    def update_response(
        self,
        connection: sqlite3.Connection,
        ticket_id: str,
        *,
        status: PqrsStatus,
        response_text: str | None,
        responded_by: str,
        responded_at: datetime,
        updated_at: datetime,
    ) -> None:
        connection.execute(
            "UPDATE pqrs_tickets"
            " SET status = ?, response_text = ?, responded_by = ?,"
            " responded_at = ?, updated_at = ?"
            " WHERE id = ?",
            (
                status.value,
                response_text,
                responded_by,
                to_iso(responded_at),
                to_iso(updated_at),
                ticket_id,
            ),
        )
