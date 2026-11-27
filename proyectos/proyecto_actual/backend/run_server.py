"""Punto de entrada del backend (modulos 1 y 2: identidad y expediente).

Uso:
    python run_server.py                      # sirve en localhost:8080
    python run_server.py --migrate            # aplica migraciones pendientes
    python run_server.py --create-user --email ... --name ... [--role AC-01]

La contrasena se toma de la variable CONTRATOTECH_BOOTSTRAP_PASSWORD o se
solicita por consola (nunca por argumento de linea de comandos).
Para conectar con Supabase / PostgreSQL defina CONTRATOTECH_DATABASE_URL (o DATABASE_URL).
"""

from __future__ import annotations

import argparse
import getpass
import logging
import os
import sys
from dataclasses import replace
from pathlib import Path

from contrato_tech.bootstrap import build_application
from contrato_tech.config import Settings
from contrato_tech.domain.identity import DomainError, parse_role, validate_password
from contrato_tech.interfaces.server import serve

PASSWORD_ENV = "CONTRATOTECH_BOOTSTRAP_PASSWORD"
LOGGER = logging.getLogger("contrato_tech")


def read_password() -> str:
    from_env = os.environ.get(PASSWORD_ENV)
    if from_env:
        return from_env
    if not sys.stdin.isatty():
        raise RuntimeError(
            f"Defina {PASSWORD_ENV} o ejecute el comando en una consola interactiva."
        )
    first = getpass.getpass("Contrasena: ")
    second = getpass.getpass("Repita la contrasena: ")
    if first != second:
        raise RuntimeError("Las contrasenas no coinciden.")
    return first


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Backend de ContratoTech - modulo de identidad (provisional)."
    )
    parser.add_argument("--host", help="Interfaz de escucha (por defecto 127.0.0.1).")
    parser.add_argument("--port", type=int, help="Puerto de escucha (por defecto 8080).")
    parser.add_argument("--db", help="Ruta del archivo SQLite.")
    parser.add_argument(
        "--migrate", action="store_true", help="Aplica migraciones pendientes y sale."
    )
    parser.add_argument(
        "--create-user",
        action="store_true",
        help="Crea un usuario local (alta inicial o soporte) y sale.",
    )
    parser.add_argument("--email", help="Correo del usuario a crear.")
    parser.add_argument("--name", help="Nombre visible del usuario a crear.")
    parser.add_argument(
        "--role",
        default="AC-01",
        help="Rol del usuario a crear: AC-01, AC-02, AC-03 o AC-04 (por defecto AC-01).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    settings = Settings.from_env()
    if args.host:
        settings = replace(settings, host=args.host)
    if args.port is not None:
        settings = replace(settings, port=args.port)
    if args.db:
        settings = replace(settings, db_path=Path(args.db).expanduser())

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )

    try:
        application = build_application(settings)
    except Exception as exc:  # noqa: BLE001 - error de arranque controlado
        print(f"No se pudo inicializar la aplicacion: {exc}", file=sys.stderr)
        return 1

    LOGGER.info("Motor de base de datos activo: %s", application.database.engine)

    try:
        if args.migrate:
            versions = application.database.applied_versions()
            print(f"Migraciones aplicadas: {', '.join(versions) if versions else 'ninguna'}")
            return 0

        if args.create_user:
            if not args.email or not args.name:
                parser.error("--create-user requiere --email y --name.")
            try:
                role = parse_role(args.role)
                password = validate_password(read_password())
                user = application.users.bootstrap_user(
                    email=args.email,
                    display_name=args.name,
                    password=password,
                    role=role,
                    source="cli",
                )
            except DomainError as exc:
                print(f"No se creo el usuario: {exc.message}", file=sys.stderr)
                return 1
            except RuntimeError as exc:
                print(str(exc), file=sys.stderr)
                return 1
            print(f"Usuario creado: {user.id} ({user.email}, {user.role.value})")
            return 0

        if not settings.secure_cookie_enabled():
            LOGGER.warning(
                "Cookies sin flag Secure (entorno local). Use TLS en proxy inverso fuera de localhost."
            )
        frontend_dir: Path | None = settings.frontend_dir
        if frontend_dir is not None and not frontend_dir.is_dir():
            LOGGER.warning(
                "No se encontro el frontend en %s; solo se sirve la API.", frontend_dir
            )
            frontend_dir = None
        serve(
            application.api,
            settings.host,
            settings.port,
            max_request_bytes=settings.max_request_bytes,
            static_dir=frontend_dir,
        )
        return 0
    finally:
        if hasattr(application.database, "close"):
            application.database.close()


if __name__ == "__main__":
    raise SystemExit(main())
