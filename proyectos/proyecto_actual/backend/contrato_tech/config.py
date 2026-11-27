"""Configuracion de la aplicacion (modulos de identidad y expediente).

Los valores por defecto son parametros de seguridad provisionales (DP-25).
Se pueden ajustar por variables de entorno, salvo el numero de iteraciones de
PBKDF2, que solo se cambia por codigo/pruebas para no debilitar el hash por
descuido. No se leen archivos .env ni se registran valores sensibles.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from datetime import timedelta
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
BACKEND_DIR = PACKAGE_DIR.parent
PROJECT_DIR = BACKEND_DIR.parent
DEFAULT_DB_PATH = BACKEND_DIR / "var" / "contratotech.db"
DEFAULT_MIGRATIONS_DIR = PACKAGE_DIR / "migrations"
DEFAULT_PG_MIGRATIONS_DIR = PACKAGE_DIR / "migrations_pg"
DEFAULT_FRONTEND_DIR = PROJECT_DIR / "frontend"

# Parametros provisionales de seguridad (DP-25).
DEFAULT_PBKDF2_ITERATIONS = 600_000
SESSION_IDLE = timedelta(minutes=30)
SESSION_ABSOLUTE = timedelta(hours=8)
MAX_FAILED_ATTEMPTS = 5
LOCK_DURATION = timedelta(minutes=15)

SESSION_COOKIE_NAME = "contratotech_session"
MAX_REQUEST_BYTES = 64 * 1024
SQLITE_TIMEOUT_SECONDS = 5.0

_LOCAL_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})


def _parse_origins(raw: str | None) -> tuple[str, ...]:
    """Orígenes explicitos permitidos para el login (VP-S-01)."""
    if not raw:
        return ()
    return tuple(
        part.strip().lower().rstrip("/") for part in raw.split(",") if part.strip()
    )


def _env_flag(name: str) -> bool | None:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return None
    value = raw.strip().lower()
    if value in {"1", "true", "yes", "si", "sí"}:
        return True
    if value in {"0", "false", "no"}:
        return False
    raise ValueError(f"Valor no valido para {name}: use 1/0, true/false.")


def _validate_database_url(raw: str | None) -> str | None:
    if raw is None or raw.strip() == "":
        return None
    cleaned = raw.strip()
    lower = cleaned.lower()
    if not (lower.startswith("postgresql://") or lower.startswith("postgres://")):
        raise ValueError(
            "CONTRATOTECH_DATABASE_URL debe usar el esquema postgresql:// o postgres://."
        )
    return cleaned


@dataclass(frozen=True)
class Settings:
    """Parametros de ejecucion del servicio."""

    db_path: Path = DEFAULT_DB_PATH
    migrations_dir: Path = DEFAULT_MIGRATIONS_DIR
    pg_migrations_dir: Path = DEFAULT_PG_MIGRATIONS_DIR
    database_url: str | None = field(default=None, repr=False)
    pg_pool_min: int = 1
    pg_pool_max: int = 10
    frontend_dir: Path = DEFAULT_FRONTEND_DIR
    host: str = "127.0.0.1"
    port: int = 8080
    password_iterations: int = DEFAULT_PBKDF2_ITERATIONS
    session_idle: timedelta = SESSION_IDLE
    session_absolute: timedelta = SESSION_ABSOLUTE
    max_failed_attempts: int = MAX_FAILED_ATTEMPTS
    lock_duration: timedelta = LOCK_DURATION
    cookie_name: str = SESSION_COOKIE_NAME
    secure_cookies: bool | None = None
    max_request_bytes: int = MAX_REQUEST_BYTES
    sqlite_timeout: float = SQLITE_TIMEOUT_SECONDS
    #: Origenes adicionales admitidos en el login (proxy inverso, VP-S-01).
    allowed_origins: tuple[str, ...] = ()

    def uses_postgres(self) -> bool:
        return bool(self.database_url)

    def secure_cookie_enabled(self, host: str | None = None) -> bool:
        """Secure activo fuera de localhost, salvo configuracion explicita."""
        if self.secure_cookies is not None:
            return self.secure_cookies
        return (host or self.host).strip().lower() not in _LOCAL_HOSTS

    @classmethod
    def from_env(cls) -> "Settings":
        host = os.environ.get("CONTRATOTECH_HOST", cls.host)
        port_raw = os.environ.get("CONTRATOTECH_PORT", str(cls.port))
        try:
            port = int(port_raw)
        except ValueError as exc:
            raise ValueError("CONTRATOTECH_PORT debe ser un numero entero.") from exc
        if not 1 <= port <= 65535:
            raise ValueError("CONTRATOTECH_PORT debe estar entre 1 y 65535.")

        db_raw = os.environ.get("CONTRATOTECH_DB_PATH")
        db_path = Path(db_raw).expanduser() if db_raw else cls.db_path
        database_url = _validate_database_url(
            os.environ.get("CONTRATOTECH_DATABASE_URL") or os.environ.get("DATABASE_URL")
        )

        frontend_raw = os.environ.get("CONTRATOTECH_FRONTEND_DIR")
        frontend_dir = (
            Path(frontend_raw).expanduser() if frontend_raw else cls.frontend_dir
        )

        return cls(
            db_path=db_path,
            database_url=database_url,
            frontend_dir=frontend_dir,
            host=host,
            port=port,
            secure_cookies=_env_flag("CONTRATOTECH_SECURE_COOKIE"),
            allowed_origins=_parse_origins(
                os.environ.get("CONTRATOTECH_ALLOWED_ORIGINS")
            ),
        )
