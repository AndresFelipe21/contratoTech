"""Repositorios SQLite del modulo de identidad.

Los metodos reciben una conexion abierta para que el caso de uso controle la
transaccion (escritura y bitacora en la misma unidad de trabajo).
"""

from __future__ import annotations

import hashlib
import hmac
import json
import sqlite3
from typing import Any, Mapping

from contrato_tech.domain.identity import (
    ConflictError,
    Role,
    Session,
    User,
    UserStatus,
    from_iso,
    to_iso,
)
from contrato_tech.infrastructure.db import INTEGRITY_ERRORS, acquire_advisory_lock

GENESIS_HASH = "0" * 64


def _canonical_payload(
    *,
    occurred_at: str,
    actor_user_id: str | None,
    action: str,
    object_type: str | None,
    object_id: str | None,
    result: str,
    metadata_json: str,
) -> str:
    return json.dumps(
        {
            "occurred_at": occurred_at,
            "actor_user_id": actor_user_id,
            "action": action,
            "object_type": object_type,
            "object_id": object_id,
            "result": result,
            "metadata": metadata_json,
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )


def _user_from_row(row: sqlite3.Row) -> User:
    return User(
        id=row["id"],
        email=row["email"],
        display_name=row["display_name"],
        role=Role(row["role"]),
        status=UserStatus(row["status"]),
        failed_attempts=row["failed_attempts"],
        locked_until=from_iso(row["locked_until"]) if row["locked_until"] else None,
        created_at=from_iso(row["created_at"]),
        updated_at=from_iso(row["updated_at"]),
        password_hash=row["password_hash"],
        password_salt=row["password_salt"],
        password_iterations=row["password_iterations"],
    )


def _session_from_row(row: sqlite3.Row) -> Session:
    return Session(
        id=row["id"],
        user_id=row["user_id"],
        token_hash=row["token_hash"],
        created_at=from_iso(row["created_at"]),
        last_seen_at=from_iso(row["last_seen_at"]),
        idle_expires_at=from_iso(row["idle_expires_at"]),
        absolute_expires_at=from_iso(row["absolute_expires_at"]),
        ip=row["ip"],
        user_agent=row["user_agent"],
        revoked_at=from_iso(row["revoked_at"]) if row["revoked_at"] else None,
    )


class UserRepository:
    def add(self, connection: sqlite3.Connection, user: User) -> None:
        try:
            connection.execute(
                "INSERT INTO users ("
                " id, email, display_name, password_hash, password_salt,"
                " password_iterations, role, status, failed_attempts, locked_until,"
                " created_at, updated_at"
                ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    user.id,
                    user.email,
                    user.display_name,
                    user.password_hash,
                    user.password_salt,
                    user.password_iterations,
                    user.role.value,
                    user.status.value,
                    user.failed_attempts,
                    to_iso(user.locked_until) if user.locked_until else None,
                    to_iso(user.created_at),
                    to_iso(user.updated_at),
                ),
            )
        except INTEGRITY_ERRORS as exc:
            raise ConflictError("Ya existe un usuario con ese correo electronico.") from exc

    def get_by_id(self, connection: sqlite3.Connection, user_id: str) -> User | None:
        row = connection.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        return _user_from_row(row) if row else None

    def get_by_email(self, connection: sqlite3.Connection, email: str) -> User | None:
        row = connection.execute(
            "SELECT * FROM users WHERE LOWER(email) = LOWER(?)", (email,)
        ).fetchone()
        return _user_from_row(row) if row else None

    def list(self, connection: sqlite3.Connection, *, limit: int, offset: int) -> list[User]:
        rows = connection.execute(
            "SELECT * FROM users ORDER BY created_at, id LIMIT ? OFFSET ?",
            (limit, offset),
        ).fetchall()
        return [_user_from_row(row) for row in rows]

    def count(self, connection: sqlite3.Connection) -> int:
        row = connection.execute("SELECT COUNT(*) AS total FROM users").fetchone()
        return int(row["total"])

    def update_login_state(
        self,
        connection: sqlite3.Connection,
        user_id: str,
        *,
        failed_attempts: int,
        locked_until,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE users SET failed_attempts = ?, locked_until = ?, updated_at = ?"
            " WHERE id = ?",
            (
                failed_attempts,
                to_iso(locked_until) if locked_until else None,
                to_iso(updated_at),
                user_id,
            ),
        )

    def update_role_status(
        self,
        connection: sqlite3.Connection,
        user_id: str,
        *,
        role: Role,
        status: UserStatus,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE users SET role = ?, status = ?, updated_at = ? WHERE id = ?",
            (role.value, status.value, to_iso(updated_at), user_id),
        )

    def update_display_name(
        self,
        connection: sqlite3.Connection,
        user_id: str,
        *,
        display_name: str,
        updated_at,
    ) -> None:
        connection.execute(
            "UPDATE users SET display_name = ?, updated_at = ? WHERE id = ?",
            (display_name, to_iso(updated_at), user_id),
        )

    def count_active_admins(
        self, connection: sqlite3.Connection, *, excluding_user_id: str | None = None
    ) -> int:
        """Administradores activos restantes (VP-S-04)."""
        if excluding_user_id:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM users"
                " WHERE role = ? AND status = ? AND id <> ?",
                (Role.ADMIN.value, UserStatus.ACTIVE.value, excluding_user_id),
            ).fetchone()
        else:
            row = connection.execute(
                "SELECT COUNT(*) AS total FROM users WHERE role = ? AND status = ?",
                (Role.ADMIN.value, UserStatus.ACTIVE.value),
            ).fetchone()
        return int(row["total"])


class SessionRepository:
    def add(self, connection: sqlite3.Connection, session: Session) -> None:
        connection.execute(
            "INSERT INTO sessions ("
            " id, user_id, token_hash, created_at, last_seen_at,"
            " idle_expires_at, absolute_expires_at, ip, user_agent, revoked_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                session.id,
                session.user_id,
                session.token_hash,
                to_iso(session.created_at),
                to_iso(session.last_seen_at),
                to_iso(session.idle_expires_at),
                to_iso(session.absolute_expires_at),
                session.ip,
                session.user_agent,
                to_iso(session.revoked_at) if session.revoked_at else None,
            ),
        )

    def get_by_token_hash(
        self, connection: sqlite3.Connection, token_hash: str
    ) -> Session | None:
        row = connection.execute(
            "SELECT * FROM sessions WHERE token_hash = ?", (token_hash,)
        ).fetchone()
        return _session_from_row(row) if row else None

    def touch(
        self,
        connection: sqlite3.Connection,
        session_id: str,
        *,
        last_seen_at,
        idle_expires_at,
    ) -> None:
        connection.execute(
            "UPDATE sessions SET last_seen_at = ?, idle_expires_at = ? WHERE id = ?",
            (to_iso(last_seen_at), to_iso(idle_expires_at), session_id),
        )

    def revoke(self, connection: sqlite3.Connection, session_id: str, *, revoked_at) -> None:
        connection.execute(
            "UPDATE sessions SET revoked_at = ? WHERE id = ? AND revoked_at IS NULL",
            (to_iso(revoked_at), session_id),
        )

    def revoke_all_for_user(
        self, connection: sqlite3.Connection, user_id: str, *, revoked_at
    ) -> int:
        cursor = connection.execute(
            "UPDATE sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL",
            (to_iso(revoked_at), user_id),
        )
        return cursor.rowcount or 0


class AuditRepository:
    """Bitacora append-only con hash encadenado (TD-06)."""

    def append(
        self,
        connection: sqlite3.Connection,
        *,
        occurred_at,
        action: str,
        result: str,
        actor_user_id: str | None = None,
        object_type: str | None = None,
        object_id: str | None = None,
        metadata: Mapping[str, Any] | None = None,
    ) -> None:
        metadata_json = json.dumps(
            dict(metadata or {}),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        )
        occurred = to_iso(occurred_at)
        acquire_advisory_lock(connection, "audit_log_chain")
        row = connection.execute(
            "SELECT entry_hash FROM audit_log ORDER BY id DESC LIMIT 1"
        ).fetchone()
        prev_hash = row["entry_hash"] if row else GENESIS_HASH
        payload = _canonical_payload(
            occurred_at=occurred,
            actor_user_id=actor_user_id,
            action=action,
            object_type=object_type,
            object_id=object_id,
            result=result,
            metadata_json=metadata_json,
        )
        entry_hash = hashlib.sha256((prev_hash + payload).encode("utf-8")).hexdigest()
        connection.execute(
            "INSERT INTO audit_log ("
            " occurred_at, actor_user_id, action, object_type, object_id,"
            " result, metadata_json, prev_hash, entry_hash"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                occurred,
                actor_user_id,
                action,
                object_type,
                object_id,
                result,
                metadata_json,
                prev_hash,
                entry_hash,
            ),
        )

    def entries(self, connection: sqlite3.Connection) -> list[dict[str, Any]]:
        rows = connection.execute("SELECT * FROM audit_log ORDER BY id").fetchall()
        return [
            {
                "id": row["id"],
                "occurred_at": row["occurred_at"],
                "actor_user_id": row["actor_user_id"],
                "action": row["action"],
                "object_type": row["object_type"],
                "object_id": row["object_id"],
                "result": row["result"],
                "metadata": json.loads(row["metadata_json"]),
                "prev_hash": row["prev_hash"],
                "entry_hash": row["entry_hash"],
            }
            for row in rows
        ]

    def verify_chain(self, connection: sqlite3.Connection) -> bool:
        previous = GENESIS_HASH
        rows = connection.execute("SELECT * FROM audit_log ORDER BY id").fetchall()
        for row in rows:
            if row["prev_hash"] != previous:
                return False
            payload = _canonical_payload(
                occurred_at=row["occurred_at"],
                actor_user_id=row["actor_user_id"],
                action=row["action"],
                object_type=row["object_type"],
                object_id=row["object_id"],
                result=row["result"],
                metadata_json=row["metadata_json"],
            )
            expected = hashlib.sha256((previous + payload).encode("utf-8")).hexdigest()
            if not hmac.compare_digest(expected, row["entry_hash"]):
                return False
            previous = row["entry_hash"]
        return True
