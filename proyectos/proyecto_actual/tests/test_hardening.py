"""Pruebas de correcciones de seguridad y coherencia del modulo 1.

- VP-S-01: validacion de Origin/Referer en el login.
- VP-S-04: proteccion del ultimo administrador activo.
- VP-A-01: modo WAL de SQLite.
"""

from __future__ import annotations

import unittest

from _support import ADMIN_EMAIL, ADMIN_PASSWORD, USER_PASSWORD, AppTestCase

from contrato_tech.domain.identity import ConflictError, Role

LOGIN_BODY = {"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD}


class LoginOriginTest(AppTestCase):
    def _login_with(self, **headers):
        return self.request(
            "POST", "/api/v1/auth/login", body=LOGIN_BODY, headers=headers
        )

    def test_origen_externo_se_rechaza(self) -> None:
        response = self._login_with(Origin="https://sitio-externo.example")
        self.assert_error(response, 403, "origin_not_allowed")
        self.assertNotIn("Set-Cookie", response.headers)

    def test_origen_nulo_se_rechaza(self) -> None:
        self.assert_error(self._login_with(Origin="null"), 403, "origin_not_allowed")

    def test_origen_del_propio_host_se_acepta(self) -> None:
        response = self._login_with(Origin="http://127.0.0.1:8080")
        self.assertEqual(response.status, 200, response.body)
        self.assertIn("Set-Cookie", response.headers)

    def test_referer_externo_se_rechaza(self) -> None:
        self.assert_error(
            self._login_with(Referer="https://sitio-externo.example/login"),
            403,
            "origin_not_allowed",
        )

    def test_referer_del_propio_host_se_acepta(self) -> None:
        response = self._login_with(Referer="http://localhost:8080/login")
        self.assertEqual(response.status, 200, response.body)

    def test_sin_cabeceras_se_permite(self) -> None:
        # Residual documentado: clientes que no son navegador no envian origen.
        response = self._login_with()
        self.assertEqual(response.status, 200, response.body)

    def test_origen_adicional_configurado(self) -> None:
        from dataclasses import replace

        from contrato_tech.interfaces.http_api import Api, Request

        api = Api(
            auth=self.app.auth,
            users=self.app.users,
            contracts=self.app.contracts,
            settings=replace(
                self.settings, allowed_origins=("https://contratos.example",)
            ),
        )
        response = api.handle(
            Request(
                method="POST",
                path="/api/v1/auth/login",
                headers={"content-type": "application/json", "origin": "https://contratos.example"},
                body=(
                    '{"email": "%s", "password": "%s"}' % (ADMIN_EMAIL, ADMIN_PASSWORD)
                ).encode("utf-8"),
                client_ip="127.0.0.1",
            )
        )
        self.assertEqual(response.status, 200)


class LastAdminTest(AppTestCase):
    def _make_second_admin(self):
        return self.create_user(Role.ADMIN, email="admin2@contrato.test")

    def test_no_queda_sin_administradores_activos(self) -> None:
        second = self._make_second_admin()
        stale_admin_auth = self.login(second.email, USER_PASSWORD)

        # El administrador original deshabilita al segundo: queda uno activo.
        admin_auth = self.login()
        self.app.users.update_user(admin_auth, second.id, status="disabled")

        # Una sesion en vuelo del administrador deshabilitado no puede dejar
        # el sistema sin administracion (VP-S-04).
        with self.assertRaises(ConflictError) as ctx:
            self.app.users.update_user(stale_admin_auth, self.admin.id, status="disabled")
        self.assertEqual(ctx.exception.status, 409)
        self.assertEqual(ctx.exception.code, "last_admin_protected")

        with self.assertRaises(ConflictError):
            self.app.users.update_user(stale_admin_auth, self.admin.id, role=Role.CLIENT)

        with self.app.database.connect() as connection:
            row = connection.execute(
                "SELECT role, status FROM users WHERE id = ?", (self.admin.id,)
            ).fetchone()
        self.assertEqual((row["role"], row["status"]), ("AC-01", "active"))

    def test_degradar_administrador_con_otro_activo_se_permite(self) -> None:
        second = self._make_second_admin()
        admin_auth = self.login()
        updated = self.app.users.update_user(admin_auth, second.id, role=Role.CLIENT)
        self.assertEqual(updated.role, Role.CLIENT)


class JournalModeTest(AppTestCase):
    def test_journal_mode_es_wal(self) -> None:
        with self.app.database.connect() as connection:
            row = connection.execute("PRAGMA journal_mode").fetchone()
        self.assertEqual(str(row[0]).lower(), "wal")

    def test_wal_persiste_en_una_conexion_nueva(self) -> None:
        from contrato_tech.infrastructure.db import Database

        reopened = Database(self.settings.db_path, self.settings.migrations_dir)
        with reopened.connect() as connection:
            row = connection.execute("PRAGMA journal_mode").fetchone()
        self.assertEqual(str(row[0]).lower(), "wal")


if __name__ == "__main__":
    unittest.main()
