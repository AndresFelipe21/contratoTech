"""Acceso a SQLite y aplicacion de migraciones numeradas (solo avance).

Convencion: `NNN_descripcion.sql`. Una migracion aplicada no se vuelve a
ejecutar ni se modifica; los cambios nuevos van en un archivo con numero mayor.
No hay rollback automatico (TD-07).
"""

from __future__ import annotations

import logging
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from contrato_tech.config import SQLITE_TIMEOUT_SECONDS
from contrato_tech.domain.identity import to_iso
from contrato_tech.infrastructure.clock import utc_now

logger = logging.getLogger(__name__)

SCHEMA_MIGRATIONS_DDL = (
    "CREATE TABLE IF NOT EXISTS schema_migrations ("
    " version TEXT PRIMARY KEY,"
    " applied_at TEXT NOT NULL"
    ")"
)


class Database:
    def __init__(
        self,
        path: Path,
        migrations_dir: Path,
        *,
        timeout: float = SQLITE_TIMEOUT_SECONDS,
    ) -> None:
        self.path = Path(path)
        self.migrations_dir = Path(migrations_dir)
        self.timeout = timeout

    # -- conexiones ---------------------------------------------------------

    def _open(self) -> sqlite3.Connection:
        connection = sqlite3.connect(
            str(self.path), timeout=self.timeout, isolation_level=None
        )
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        # VP-A-01: la arquitectura declara WAL; el modo persiste en el archivo,
        # por lo que reafirmarlo en cada conexion es inocuo y verificable.
        mode = connection.execute("PRAGMA journal_mode = WAL").fetchone()
        if mode is None or str(mode[0]).lower() != "wal":
            connection.close()
            raise RuntimeError(
                "No se pudo activar el modo WAL en la base de datos SQLite."
            )
        return connection

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        """Conexion de lectura en modo autocommit."""
        connection = self._open()
        try:
            yield connection
        finally:
            connection.close()

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        """Transaccion de escritura (BEGIN IMMEDIATE, commit o rollback)."""
        connection = self._open()
        try:
            connection.execute("BEGIN IMMEDIATE")
            try:
                yield connection
            except BaseException:
                connection.execute("ROLLBACK")
                raise
            connection.execute("COMMIT")
        finally:
            connection.close()

    # -- migraciones --------------------------------------------------------

    def initialize(self) -> tuple[str, ...]:
        """Crea la base si falta y aplica migraciones pendientes.

        Devuelve las versiones aplicadas en esta llamada.
        """
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as connection:
            connection.execute(SCHEMA_MIGRATIONS_DDL)

        applied: list[str] = []
        for script_path in self._pending_scripts():
            self._apply_script(script_path)
            applied.append(script_path.stem)
            logger.info("Migracion aplicada: %s", script_path.name)
        return tuple(applied)

    def applied_versions(self) -> tuple[str, ...]:
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT version FROM schema_migrations ORDER BY version"
            ).fetchall()
        return tuple(row["version"] for row in rows)

    def _pending_scripts(self) -> list[Path]:
        if not self.migrations_dir.is_dir():
            raise FileNotFoundError(
                f"No existe el directorio de migraciones: {self.migrations_dir}"
            )
        done = set(self.applied_versions())
        scripts = sorted(
            (path for path in self.migrations_dir.glob("*.sql") if path.is_file()),
            key=lambda path: path.name,
        )
        return [path for path in scripts if path.stem not in done]

    def _apply_script(self, script_path: Path) -> None:
        script = script_path.read_text(encoding="utf-8")
        connection = self._open()
        try:
            connection.executescript(script)
            connection.execute(
                "INSERT INTO schema_migrations (version, applied_at) VALUES (?, ?)",
                (script_path.stem, to_iso(utc_now())),
            )
        finally:
            connection.close()
