"""Pruebas de administracion de usuarios y bitacora (F-22.1, RN-11)."""

from __future__ import annotations

import sqlite3
import unittest

import _support
from _support import ADMIN_EMAIL, USER_PASSWORD, AppTestCase

from contrato_tech.domain.identity import AuthenticationError, Role
from contrato_tech.infrastructure.repositories import AuditRepository


class UserCreationTest(AppTestCase):
    def test_alta_devuelve_campos_publicos(self) -> None:
        auth = self.login()
        response = self.request(
            "POST",
            "/api/v1/users",
            auth=auth,
            body={
                "email": "Nuevo.Usuario@Contrato.Test",
                "display_name": "  Nuevo   Usuario ",
                "password": USER_PASSWORD,
                "role": "AC-02",
            },
        )
        self.assertEqual(response.status, 201)
        user = response.json()["user"]
        self.assertEqual(user["email"], "nuevo.usuario@contrato.test")
        self.assertEqual(user["display_name"], "Nuevo Usuario")
        self.assertEqual(user["role"], "AC-02")
        self.assertEqual(user["status"], "active")
        for sensitive in ("password", "password_hash", "password_salt", "failed_attempts"):
            self.assertNotIn(sensitive, user)
        self.assertIn(("user_create", "success"), self.audit_actions())

    def test_correo_duplicado_devuelve_409(self) -> None:
        auth = self.login()
        body = {
            "email": ADMIN_EMAIL,
            "display_name": "Duplicado",
            "password": USER_PASSWORD,
            "role": "AC-02",
        }
        response = self.request("POST", "/api/v1/users", auth=auth, body=body)
        self.assert_error(response, 409, "conflict")

    def test_validaciones_devuelven_422(self) -> None:
        auth = self.login()
        base = {
            "email": "valido@contrato.test",
            "display_name": "Valido",
            "password": USER_PASSWORD,
            "role": "AC-02",
        }
        cases = [
            {"email": "sin-arroba"},
            {"email": ""},
            {"display_name": " "},
            {"password": "corta-12345"},
            {"role": "AC-99"},
            {"role": None},
        ]
        for change in cases:
            with self.subTest(change=change):
                body = dict(base)
                body.update(change)
                response = self.request("POST", "/api/v1/users", auth=auth, body=body)
                self.assert_error(response, 422, "validation_error")

    def test_campo_no_permitido_devuelve_422(self) -> None:
        auth = self.login()
        response = self.request(
            "PATCH",
            f"/api/v1/users/{self.admin.id}",
            auth=auth,
            body={"email": "otro@contrato.test"},
        )
        self.assert_error(response, 422, "validation_error")


class UserUpdateTest(AppTestCase):
    def test_cambio_de_rol(self) -> None:
        user = self.create_user(Role.CLIENT)
        auth = self.login()
        response = self.request(
            "PATCH", f"/api/v1/users/{user.id}", auth=auth, body={"role": "AC-03"}
        )
        self.assertEqual(response.status, 200)
        self.assertEqual(response.json()["user"]["role"], "AC-03")
        self.assertIn(("user_update", "success"), self.audit_actions())

    def test_autoasignacion_de_rol_bloqueada(self) -> None:
        auth = self.login()
        response = self.request(
            "PATCH",
            f"/api/v1/users/{self.admin.id}",
            auth=auth,
            body={"role": "AC-02"},
        )
        self.assert_error(response, 403, "self_assignment_forbidden")
        with self.app.database.connect() as connection:
            row = connection.execute(
                "SELECT role FROM users WHERE id = ?", (self.admin.id,)
            ).fetchone()
        self.assertEqual(row["role"], "AC-01")
        self.assertIn(("access_denied", "denied"), self.audit_actions())

    def test_autoasignacion_de_estado_bloqueada(self) -> None:
        auth = self.login()
        response = self.request(
            "PATCH",
            f"/api/v1/users/{self.admin.id}",
            auth=auth,
            body={"status": "disabled"},
        )
        self.assert_error(response, 403, "self_assignment_forbidden")
        with self.app.database.connect() as connection:
            row = connection.execute(
                "SELECT status FROM users WHERE id = ?", (self.admin.id,)
            ).fetchone()
        self.assertEqual(row["status"], "active")

    def test_usuario_inexistente_404(self) -> None:
        auth = self.login()
        response = self.request(
            "PATCH", "/api/v1/users/no-existe", auth=auth, body={"role": "AC-02"}
        )
        self.assert_error(response, 404, "not_found")

    def test_cambio_de_rol_invalida_sesiones(self) -> None:
        user = self.create_user(Role.CLIENT)
        client_auth = self.login(user.email, USER_PASSWORD)
        self.app.auth.authenticate(client_auth.token)

        admin_auth = self.login()
        self.app.users.update_user(admin_auth, user.id, role=Role.DEVELOPER)

        with self.assertRaises(AuthenticationError):
            self.app.auth.authenticate(client_auth.token)

    def test_deshabilitar_invalida_sesiones(self) -> None:
        user = self.create_user(Role.DEVELOPER)
        user_auth = self.login(user.email, USER_PASSWORD)
        admin_auth = self.login()
        self.app.users.update_user(admin_auth, user.id, status="disabled")
        with self.assertRaises(AuthenticationError):
            self.app.auth.authenticate(user_auth.token)


class AuditLogTest(AppTestCase):
    def test_eventos_registrados(self) -> None:
        auth = self.login()
        self.create_user(Role.CLIENT)
        self.request(
            "POST",
            "/api/v1/users",
            auth=auth,
            body={
                "email": "auditado@contrato.test",
                "display_name": "Auditado",
                "password": USER_PASSWORD,
                "role": "AC-02",
            },
        )
        actions = self.audit_actions()
        self.assertIn(("login", "success"), actions)
        self.assertIn(("user_create", "success"), actions)

    def test_bitacora_es_append_only(self) -> None:
        self.login()
        with self.app.database.connect() as connection:
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute("UPDATE audit_log SET result = 'denied' WHERE id = 1")
            with self.assertRaises(sqlite3.DatabaseError):
                connection.execute("DELETE FROM audit_log WHERE id = 1")
            total = connection.execute("SELECT COUNT(*) AS total FROM audit_log").fetchone()
        self.assertGreaterEqual(total["total"], 1)

    def test_cadena_de_hash_integra(self) -> None:
        self.login()
        self.create_user(Role.REVIEWER)
        entries = self.audit_entries()
        self.assertGreaterEqual(len(entries), 3)
        previous = "0" * 64
        for entry in entries:
            self.assertEqual(entry["prev_hash"], previous)
            self.assertEqual(len(entry["entry_hash"]), 64)
            previous = entry["entry_hash"]
        with self.app.database.connect() as connection:
            self.assertTrue(AuditRepository().verify_chain(connection))


if __name__ == "__main__":
    unittest.main()
