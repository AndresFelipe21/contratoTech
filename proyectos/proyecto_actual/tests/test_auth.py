"""Pruebas de autenticacion, bloqueo y sesiones (RF-01, DP-25, F-01)."""

from __future__ import annotations

import unittest
from dataclasses import replace

import _support
from _support import ADMIN_EMAIL, ADMIN_PASSWORD, USER_PASSWORD, AppTestCase

from contrato_tech.domain.identity import (
    AuthenticationError,
    EXPIRED_SESSION_MESSAGE,
    GENERIC_CREDENTIALS_MESSAGE,
    LockedError,
    Role,
)
from contrato_tech.infrastructure.security import hash_session_token
from contrato_tech.interfaces.http_api import Api


class LoginTest(AppTestCase):
    def _failed_login(self, password: str = "ClaveIncorrecta-2026") -> None:
        with self.assertRaises((AuthenticationError, LockedError)):
            self.login(password=password)

    def test_login_correcto_crea_sesion(self) -> None:
        auth = self.login()
        self.assertEqual(auth.user.email, ADMIN_EMAIL)
        self.assertTrue(auth.token)
        self.assertTrue(auth.csrf_token)
        self.assertEqual(auth.session.user_id, self.admin.id)

        current = self.app.auth.authenticate(auth.token)
        self.assertEqual(current.user.id, self.admin.id)
        self.assertEqual(current.csrf_token, auth.csrf_token)
        self.assertIn(("login", "success"), self.audit_actions())

    def test_contrasena_incorrecta_es_generica(self) -> None:
        with self.assertRaises(AuthenticationError) as wrong_password:
            self.login(password="ClaveIncorrecta-2026")
        with self.assertRaises(AuthenticationError) as unknown_user:
            self.login(email="desconocido@contrato.test", password="ClaveIncorrecta-2026")

        self.assertEqual(wrong_password.exception.message, GENERIC_CREDENTIALS_MESSAGE)
        self.assertEqual(unknown_user.exception.message, GENERIC_CREDENTIALS_MESSAGE)
        self.assertEqual(wrong_password.exception.code, unknown_user.exception.code)

    def test_bloqueo_tras_cinco_intentos(self) -> None:
        for _ in range(4):
            self._failed_login()
        with self.assertRaises(LockedError):
            self.login(password="ClaveIncorrecta-2026")
        # Con la contrasena correcta sigue bloqueado.
        with self.assertRaises(LockedError):
            self.login()

        entries = self.audit_entries()
        failures = [e for e in entries if e["action"] == "login" and e["result"] == "failure"]
        bad_password = [e for e in failures if e["metadata"].get("reason") == "bad_password"]
        self.assertEqual(len(bad_password), 5)
        self.assertTrue(bad_password[-1]["metadata"].get("locked"))
        self.assertEqual(failures[-1]["metadata"].get("reason"), "locked")

    def test_desbloqueo_tras_ventana(self) -> None:
        for _ in range(5):
            self._failed_login()
        self.clock.advance(minutes=15, seconds=1)
        auth = self.login()
        self.assertEqual(auth.user.id, self.admin.id)

    def test_usuario_deshabilitado_no_inicia_sesion(self) -> None:
        user = self.create_user(Role.CLIENT, email="cliente-off@contrato.test")
        admin_auth = self.login()
        self.app.users.update_user(admin_auth, user.id, status="disabled")

        with self.assertRaises(AuthenticationError) as ctx:
            self.login(user.email, USER_PASSWORD)
        self.assertEqual(ctx.exception.message, GENERIC_CREDENTIALS_MESSAGE)


class SessionTest(AppTestCase):
    def test_token_no_se_almacena_en_claro(self) -> None:
        auth = self.login()
        with self.app.database.connect() as connection:
            row = connection.execute("SELECT * FROM sessions").fetchone()
        self.assertIsNotNone(row)
        self.assertEqual(row["token_hash"], hash_session_token(auth.token))
        self.assertNotEqual(row["token_hash"], auth.token)
        for value in tuple(row):
            if isinstance(value, str):
                self.assertNotIn(auth.token, value)
                self.assertNotIn(auth.csrf_token, value)

    def test_expiracion_por_inactividad(self) -> None:
        auth = self.login()
        self.clock.advance(minutes=31)
        with self.assertRaises(AuthenticationError) as ctx:
            self.app.auth.authenticate(auth.token)
        self.assertEqual(ctx.exception.message, EXPIRED_SESSION_MESSAGE)
        with self.app.database.connect() as connection:
            row = connection.execute(
                "SELECT revoked_at FROM sessions WHERE id = ?", (auth.session.id,)
            ).fetchone()
        self.assertIsNotNone(row["revoked_at"])

    def test_inactividad_se_renueva_con_actividad(self) -> None:
        auth = self.login()
        self.clock.advance(minutes=20)
        self.app.auth.authenticate(auth.token)
        self.clock.advance(minutes=20)  # 40 min desde el login, 20 desde el uso
        current = self.app.auth.authenticate(auth.token)
        self.assertEqual(current.user.id, self.admin.id)

    def test_expiracion_absoluta(self) -> None:
        auth = self.login()
        for _ in range(23):  # 460 minutos con actividad cada 20
            self.clock.advance(minutes=20)
            self.app.auth.authenticate(auth.token)
        self.clock.advance(minutes=19)  # 479: aun valida
        self.app.auth.authenticate(auth.token)
        self.clock.advance(minutes=1)  # 480: limite absoluto (8 h)
        with self.assertRaises(AuthenticationError) as ctx:
            self.app.auth.authenticate(auth.token)
        self.assertEqual(ctx.exception.message, EXPIRED_SESSION_MESSAGE)

    def test_logout_revoca_sesion(self) -> None:
        auth = self.login()
        self.app.auth.logout(auth.token)
        with self.assertRaises(AuthenticationError):
            self.app.auth.authenticate(auth.token)
        self.assertIn(("logout", "success"), self.audit_actions())

    def test_token_desconocido_no_autentica(self) -> None:
        with self.assertRaises(AuthenticationError):
            self.app.auth.authenticate("token-inventado")


class CookieTest(AppTestCase):
    def test_cookie_local_sin_secure(self) -> None:
        response = self.request(
            "POST",
            "/api/v1/auth/login",
            body={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD},
        )
        self.assertEqual(response.status, 200)
        cookie = response.headers["Set-Cookie"]
        self.assertIn("HttpOnly", cookie)
        self.assertIn("SameSite=Strict", cookie)
        self.assertIn("Path=/", cookie)
        self.assertNotIn("Secure", cookie)
        self.assertNotIn(ADMIN_PASSWORD, cookie)

    def test_cookie_secure_fuera_de_localhost(self) -> None:
        api = Api(
            auth=self.app.auth,
            users=self.app.users,
            settings=replace(self.settings, secure_cookies=True),
        )
        from contrato_tech.interfaces.http_api import Request

        response = api.handle(
            Request(
                method="POST",
                path="/api/v1/auth/login",
                headers={"content-type": "application/json"},
                body=(
                    '{"email": "%s", "password": "%s"}'
                    % (ADMIN_EMAIL, ADMIN_PASSWORD)
                ).encode("utf-8"),
                client_ip="127.0.0.1",
            )
        )
        self.assertEqual(response.status, 200)
        self.assertIn("Secure", response.headers["Set-Cookie"])

    def test_logout_limpia_cookie(self) -> None:
        auth = self.login()
        response = self.request("POST", "/api/v1/auth/logout", auth=auth)
        self.assertEqual(response.status, 200)
        self.assertIn("Max-Age=0", response.headers["Set-Cookie"])


class MeEndpointTest(AppTestCase):
    def test_me_devuelve_usuario_y_csrf(self) -> None:
        auth = self.login()
        response = self.request("GET", "/api/v1/auth/me", auth=auth)
        self.assertEqual(response.status, 200)
        payload = response.json()
        self.assertEqual(payload["user"]["email"], ADMIN_EMAIL)
        self.assertEqual(payload["csrf_token"], auth.csrf_token)
        self.assertIn("idle_expires_at", payload["session"])
        self.assertNotIn("password_hash", payload["user"])

    def test_me_sin_sesion_401(self) -> None:
        response = self.request("GET", "/api/v1/auth/me")
        self.assert_error(response, 401, "unauthenticated")


class RegisterTest(AppTestCase):
    def test_registro_cliente_inicia_sesion(self) -> None:
        response = self.request(
            "POST",
            "/api/v1/auth/register",
            body={
                "email": "nuevo.cliente@local.test",
                "display_name": "Nuevo Cliente",
                "password": "ClaveSegura12345!",
                "role": "AC-02",
            },
        )
        self.assertEqual(response.status, 201)
        payload = response.json()
        self.assertEqual(payload["user"]["email"], "nuevo.cliente@local.test")
        self.assertEqual(payload["user"]["role"], "AC-02")
        self.assertTrue(payload["csrf_token"])
        self.assertIn("Set-Cookie", response.headers)

    def test_registro_rechaza_rol_privilegiado(self) -> None:
        for role in ("AC-01", "AC-04"):
            response = self.request(
                "POST",
                "/api/v1/auth/register",
                body={
                    "email": f"intento.{role.lower()}@local.test",
                    "display_name": "Intento Privilegiado",
                    "password": "ClaveSegura12345!",
                    "role": role,
                },
            )
            self.assert_error(response, 403, "forbidden")

    def test_registro_correo_duplicado_409(self) -> None:
        response = self.request(
            "POST",
            "/api/v1/auth/register",
            body={
                "email": ADMIN_EMAIL,
                "display_name": "Duplicado",
                "password": "ClaveSegura12345!",
                "role": "AC-03",
            },
        )
        self.assert_error(response, 409, "conflict")


if __name__ == "__main__":
    unittest.main()
