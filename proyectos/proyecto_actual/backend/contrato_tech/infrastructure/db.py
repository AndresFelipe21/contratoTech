"""Acceso a base de datos (SQLite local y PostgreSQL / Supabase).

Convencion de migraciones: `NNN_descripcion.sql` (solo avance).
Una migracion aplicada no se vuelve a ejecutar ni se modifica; los cambios
nuevos van en un archivo con numero mayor. No hay rollback automatico (TD-07).
"""

from __future__ import annotations

import logging
import re
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator, Sequence
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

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

PG_SCHEMA_MIGRATIONS_DDL = """
CREATE TABLE IF NOT EXISTS public.schema_migrations (
    version TEXT PRIMARY KEY,
    applied_at TEXT NOT NULL
);
ALTER TABLE public.schema_migrations ENABLE ROW LEVEL SECURITY;
DO $$
BEGIN
    REVOKE ALL ON TABLE public.schema_migrations FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
"""

_DOLLAR_TAG_RE = re.compile(r"\$(?:[A-Za-z_][A-Za-z0-9_]*)?\$")
_LOCAL_PG_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})


class DatabaseIntegrityError(Exception):
    """Error de integridad normalizado para motores distintos de SQLite."""


INTEGRITY_ERRORS: tuple[type[BaseException], ...] = (
    sqlite3.IntegrityError,
    DatabaseIntegrityError,
)


def acquire_advisory_lock(connection: Any, key: str) -> None:
    """Solicita bloqueo transaccional en PostgreSQL; sin efecto en SQLite."""
    advisory_lock = getattr(connection, "advisory_lock", None)
    if callable(advisory_lock):
        advisory_lock(key)


def translate_qmark_to_pyformat(sql: str) -> str:
    """Convierte marcadores `?` (SQLite) a `%s` (psycopg) fuera de literales/comentarios."""
    out: list[str] = []
    i = 0
    length = len(sql)
    while i < length:
        ch = sql[i]
        if ch == "'":
            out.append(ch)
            i += 1
            while i < length:
                out.append(sql[i])
                if sql[i] == "'":
                    if i + 1 < length and sql[i + 1] == "'":
                        out.append("'")
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            continue
        if ch == '"':
            out.append(ch)
            i += 1
            while i < length:
                out.append(sql[i])
                if sql[i] == '"':
                    if i + 1 < length and sql[i + 1] == '"':
                        out.append('"')
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            continue
        if ch == "-" and i + 1 < length and sql[i + 1] == "-":
            end = sql.find("\n", i)
            if end == -1:
                out.append(sql[i:])
                break
            out.append(sql[i : end + 1])
            i = end + 1
            continue
        if ch == "/" and i + 1 < length and sql[i + 1] == "*":
            end = sql.find("*/", i + 2)
            if end == -1:
                out.append(sql[i:])
                break
            out.append(sql[i : end + 2])
            i = end + 2
            continue
        if ch == "$":
            match = _DOLLAR_TAG_RE.match(sql, i)
            if match:
                tag = match.group(0)
                end = sql.find(tag, match.end())
                if end == -1:
                    out.append(sql[i:])
                    break
                out.append(sql[i : end + len(tag)])
                i = end + len(tag)
                continue
        if ch == "?":
            out.append("%s")
        elif ch == "%":
            out.append("%%")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def normalize_postgres_dsn(dsn: str) -> str:
    """Valida el DSN de PostgreSQL y exige TLS (`sslmode=require`) en hosts remotos."""
    cleaned = (dsn or "").strip()
    lower = cleaned.lower()
    if not (lower.startswith("postgresql://") or lower.startswith("postgres://")):
        raise ValueError(
            "La cadena de conexion PostgreSQL debe usar postgresql:// o postgres://."
        )
    parts = urlsplit(cleaned)
    host = (parts.hostname or "").strip().lower()
    params = parse_qsl(parts.query, keep_blank_values=True)
    has_sslmode = any(key.lower() == "sslmode" for key, _ in params)
    if host and host not in _LOCAL_PG_HOSTS and not has_sslmode:
        params.append(("sslmode", "require"))
    return urlunsplit(
        (parts.scheme, parts.netloc, parts.path, urlencode(params), parts.fragment)
    )


class Database:
    engine = "sqlite"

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

    def close(self) -> None:
        """Mantiene paridad de interfaz con PostgresDatabase."""


class _PostgresConnection:
    """Adaptador de conexion psycopg compatible con los repositorios del proyecto."""

    def __init__(self, raw: Any, integrity_error_cls: type[BaseException]) -> None:
        self._raw = raw
        self._integrity_error_cls = integrity_error_cls

    def execute(self, sql: str, params: Sequence[Any] = ()) -> Any:
        translated = translate_qmark_to_pyformat(sql)
        try:
            return self._raw.execute(translated, params or None)
        except self._integrity_error_cls as exc:
            raise DatabaseIntegrityError(str(exc)) from exc

    def executemany(
        self, sql: str, seq_of_params: Sequence[Sequence[Any]]
    ) -> Any:
        translated = translate_qmark_to_pyformat(sql)
        cursor = self._raw.cursor()
        try:
            cursor.executemany(translated, seq_of_params)
            return cursor
        except self._integrity_error_cls as exc:
            raise DatabaseIntegrityError(str(exc)) from exc

    def execute_script(self, sql: str) -> None:
        """Ejecuta SQL DDL/PLpgSQL sin traducir placeholders."""
        self._raw.execute(sql)

    def advisory_lock(self, key: str) -> None:
        """Bloqueo transaccional por clave logica para evitar carreras entre workers."""
        self._raw.execute("SELECT pg_advisory_xact_lock(hashtext(%s))", (key,))


class PostgresDatabase:
    """Backend PostgreSQL / Supabase basado en psycopg3 y pool de conexiones."""

    engine = "postgresql"

    def __init__(
        self,
        dsn: str,
        migrations_dir: Path,
        *,
        min_size: int = 1,
        max_size: int = 10,
    ) -> None:
        self._dsn = normalize_postgres_dsn(dsn)
        self.migrations_dir = Path(migrations_dir)
        self._min_size = min_size
        self._max_size = max_size
        self._psycopg, self._dict_row, self._integrity_error, self._pool_cls = (
            self._load_driver()
        )
        self._pool: Any = None

    @staticmethod
    def _load_driver() -> tuple[Any, Any, type[BaseException], Any]:
        try:
            import psycopg
            from psycopg.errors import IntegrityError
            from psycopg.rows import dict_row
        except ImportError as exc:
            raise RuntimeError(
                "Falta el driver de PostgreSQL. Instale las dependencias con: "
                "pip install -r backend/requirements.txt"
            ) from exc

        try:
            from psycopg_pool import ConnectionPool
        except ImportError:
            ConnectionPool = None
        return psycopg, dict_row, IntegrityError, ConnectionPool

    def _get_pool(self) -> Any:
        if self._pool is None and self._pool_cls is not None:
            # `prepare_threshold=None` evita conflictos con PgBouncer en modo transaccion.
            self._pool = self._pool_cls(
                self._dsn,
                min_size=self._min_size,
                max_size=self._max_size,
                open=True,
                kwargs={
                    "row_factory": self._dict_row,
                    "prepare_threshold": None,
                    "autocommit": True,
                },
            )
        return self._pool

    @contextmanager
    def _raw_connection(self) -> Iterator[Any]:
        pool = self._get_pool()
        if pool is not None:
            with pool.connection() as conn:
                yield conn
            return
        with self._psycopg.connect(
            self._dsn,
            row_factory=self._dict_row,
            prepare_threshold=None,
            autocommit=True,
        ) as conn:
            yield conn

    @contextmanager
    def connect(self) -> Iterator[_PostgresConnection]:
        """Conexion de lectura en modo autocommit."""
        with self._raw_connection() as raw:
            yield _PostgresConnection(raw, self._integrity_error)

    @contextmanager
    def transaction(self) -> Iterator[_PostgresConnection]:
        """Transaccion explicita (BEGIN / COMMIT / ROLLBACK)."""
        with self._raw_connection() as raw:
            raw.execute("BEGIN")
            adapter = _PostgresConnection(raw, self._integrity_error)
            try:
                yield adapter
            except BaseException:
                raw.execute("ROLLBACK")
                raise
            raw.execute("COMMIT")

    # -- migraciones --------------------------------------------------------

    def initialize(self) -> tuple[str, ...]:
        """Aplica las migraciones SQL de PostgreSQL pendientes bajo lock transaccional."""
        if not self.migrations_dir.is_dir():
            raise FileNotFoundError(
                f"No existe el directorio de migraciones: {self.migrations_dir}"
            )
        applied: list[str] = []
        with self.transaction() as connection:
            connection.advisory_lock("contratotech_migrations")
            connection.execute_script(PG_SCHEMA_MIGRATIONS_DDL)
            rows = connection.execute(
                "SELECT version FROM public.schema_migrations ORDER BY version"
            ).fetchall()
            done = {row["version"] for row in rows}
            scripts = sorted(
                (path for path in self.migrations_dir.glob("*.sql") if path.is_file()),
                key=lambda path: path.name,
            )
            for script_path in scripts:
                if script_path.stem in done:
                    continue
                connection.execute_script(script_path.read_text(encoding="utf-8"))
                connection.execute(
                    "INSERT INTO public.schema_migrations (version, applied_at)"
                    " VALUES (?, ?)",
                    (script_path.stem, to_iso(utc_now())),
                )
                applied.append(script_path.stem)
                logger.info("Migracion PostgreSQL aplicada: %s", script_path.name)
        return tuple(applied)

    def applied_versions(self) -> tuple[str, ...]:
        with self.connect() as connection:
            rows = connection.execute(
                "SELECT version FROM public.schema_migrations ORDER BY version"
            ).fetchall()
        return tuple(row["version"] for row in rows)

    def close(self) -> None:
        if self._pool is not None:
            self._pool.close()
            self._pool = None
