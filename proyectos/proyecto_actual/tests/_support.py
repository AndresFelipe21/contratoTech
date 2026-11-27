"""Utilidades compartidas por las pruebas del modulo de identidad.

Este archivo no se descubre como prueba (no empieza por `test`).
Configura `sys.path` para importar el paquete `contrato_tech` sin instalar nada.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any, Mapping
from uuid import uuid4

BACKEND_DIR = Path(__file__).resolve().parents[1] / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from contrato_tech.bootstrap import Application, build_application  # noqa: E402
from contrato_tech.config import Settings  # noqa: E402
from contrato_tech.domain.identity import Role  # noqa: E402
from contrato_tech.infrastructure.repositories import AuditRepository  # noqa: E402
from contrato_tech.interfaces.http_api import Request, Response  # noqa: E402

# Coste reducido solo en pruebas; el valor real (600.000) se verifica aparte.
TEST_PBKDF2_ITERATIONS = 1_000
ADMIN_EMAIL = "admin@contrato.test"
ADMIN_PASSWORD = "AdminPass-2026-segura"
USER_PASSWORD = "UsuarioPass-2026"


class FakeClock:
    """Reloj controlado para probar expiraciones sin esperar."""

    def __init__(self, start: datetime) -> None:
        self._current = start

    def __call__(self) -> datetime:
        return self._current

    def advance(
        self, *, minutes: int = 0, hours: int = 0, seconds: int = 0
    ) -> datetime:
        self._current += timedelta(minutes=minutes, hours=hours, seconds=seconds)
        return self._current

    def set(self, value: datetime) -> None:
        self._current = value


class AppTestCase(unittest.TestCase):
    password_iterations = TEST_PBKDF2_ITERATIONS

    def setUp(self) -> None:
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        self.settings = Settings(
            db_path=Path(self._tmpdir.name) / "contratotech_test.db",
            password_iterations=self.password_iterations,
            secure_cookies=False,
        )
        self.clock = FakeClock(datetime(2026, 3, 1, 9, 0, tzinfo=UTC))
        self.app: Application = build_application(self.settings, now=self.clock)
        self.admin = self.app.users.bootstrap_user(
            email=ADMIN_EMAIL,
            display_name="Administrador de prueba",
            password=ADMIN_PASSWORD,
            role=Role.ADMIN,
            source="test",
        )

    # -- sesiones -----------------------------------------------------------

    def login(self, email: str = ADMIN_EMAIL, password: str = ADMIN_PASSWORD):
        return self.app.auth.login(email, password)

    def create_user(
        self,
        role: Role,
        *,
        email: str | None = None,
        password: str = USER_PASSWORD,
        display_name: str | None = None,
    ):
        admin_auth = self.login()
        return self.app.users.create_user(
            admin_auth,
            email=email or f"user-{uuid4().hex[:12]}@contrato.test",
            display_name=display_name or f"Usuario {role.value}",
            password=password,
            role=role,
        )

    # -- API ----------------------------------------------------------------

    def request(
        self,
        method: str,
        path: str,
        *,
        auth=None,
        body: Mapping[str, Any] | None = None,
        csrf: str | bool | None = "auto",
        headers: Mapping[str, str] | None = None,
        query: Mapping[str, str] | None = None,
        cookies: Mapping[str, str] | None = None,
    ) -> Response:
        raw_body = b""
        if body is not None:
            raw_body = json.dumps(body).encode("utf-8")
        request_headers = {"content-type": "application/json"}
        if headers:
            request_headers.update(
                {name.lower(): value for name, value in headers.items()}
            )
        if csrf == "auto":
            if auth is not None and method.upper() in {"POST", "PATCH", "PUT", "DELETE"}:
                request_headers["x-csrf-token"] = auth.csrf_token
        elif csrf:
            request_headers["x-csrf-token"] = str(csrf)

        jar: dict[str, str] = dict(cookies or {})
        if auth is not None and cookies is None:
            jar[self.settings.cookie_name] = auth.token

        return self.app.api.handle(
            Request(
                method=method,
                path=path,
                query=query or {},
                headers=request_headers,
                body=raw_body,
                cookies=jar,
                client_ip="127.0.0.1",
            )
        )

    def assert_error(self, response: Response, status: int, code: str | None = None):
        self.assertEqual(response.status, status, response.body)
        payload = response.json()
        self.assertIn("error", payload)
        self.assertIn("code", payload["error"])
        self.assertIn("message", payload["error"])
        if code is not None:
            self.assertEqual(payload["error"]["code"], code)
        return payload["error"]

    # -- bitacora -----------------------------------------------------------

    def audit_entries(self) -> list[dict[str, Any]]:
        with self.app.database.connect() as connection:
            return AuditRepository().entries(connection)

    def audit_actions(self) -> list[tuple[str, str]]:
        return [(entry["action"], entry["result"]) for entry in self.audit_entries()]
