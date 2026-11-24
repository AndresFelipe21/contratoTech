"""Pruebas de RBAC y CSRF en la API (RF-02, CA-RF-02)."""

from __future__ import annotations

import unittest

import _support
from _support import ADMIN_EMAIL, USER_PASSWORD, AppTestCase

from contrato_tech.domain.identity import Role


class RbacTest(AppTestCase):
    def _auth_for(self, role: Role):
        user = self.create_user(role)
        return user, self.login(user.email, USER_PASSWORD)

    def test_roles_no_administrativos_reciben_403(self) -> None:
        for role in (Role.CLIENT, Role.DEVELOPER, Role.REVIEWER):
            with self.subTest(role=role.value):
                user, auth = self._auth_for(role)
                self.assert_error(
                    self.request("GET", "/api/v1/users", auth=auth), 403, "forbidden"
                )
                self.assert_error(
                    self.request(
                        "POST",
                        "/api/v1/users",
                        auth=auth,
                        body={
                            "email": "intruso@contrato.test",
                            "display_name": "Intruso",
                            "password": USER_PASSWORD,
                            "role": "AC-01",
                        },
                    ),
                    403,
                    "forbidden",
                )
                self.assert_error(
                    self.request(
                        "PATCH",
                        f"/api/v1/users/{self.admin.id}",
                        auth=auth,
                        body={"role": "AC-03"},
                    ),
                    403,
                    "forbidden",
                )
                self.assertEqual(user.role, role)

    def test_administrador_puede_gestionar_usuarios(self) -> None:
        auth = self.login()
        response = self.request("GET", "/api/v1/users", auth=auth)
        self.assertEqual(response.status, 200)
        payload = response.json()
        self.assertEqual(payload["total"], 1)
        self.assertEqual(payload["users"][0]["email"], ADMIN_EMAIL)

        response = self.request(
            "POST",
            "/api/v1/users",
            auth=auth,
            body={
                "email": "nuevo@contrato.test",
                "display_name": "Nuevo Usuario",
                "password": USER_PASSWORD,
                "role": "AC-02",
            },
        )
        self.assertEqual(response.status, 201)

    def test_sin_sesion_devuelve_401(self) -> None:
        self.assert_error(self.request("GET", "/api/v1/users"), 401, "unauthenticated")
        self.assert_error(
            self.request(
                "POST",
                "/api/v1/users",
                body={
                    "email": "x@contrato.test",
                    "display_name": "X",
                    "password": USER_PASSWORD,
                    "role": "AC-02",
                },
            ),
            401,
            "unauthenticated",
        )

    def test_csrf_obligatorio_en_escritura(self) -> None:
        auth = self.login()
        body = {
            "email": "csrf@contrato.test",
            "display_name": "Sin CSRF",
            "password": USER_PASSWORD,
            "role": "AC-02",
        }
        self.assert_error(
            self.request("POST", "/api/v1/users", auth=auth, body=body, csrf=False),
            403,
            "csrf_invalid",
        )
        self.assert_error(
            self.request("POST", "/api/v1/users", auth=auth, body=body, csrf="token-falso"),
            403,
            "csrf_invalid",
        )
        response = self.request("POST", "/api/v1/users", auth=auth, body=body)
        self.assertEqual(response.status, 201)

    def test_csrf_obligatorio_en_logout(self) -> None:
        auth = self.login()
        self.assert_error(
            self.request("POST", "/api/v1/auth/logout", auth=auth, csrf=False),
            403,
            "csrf_invalid",
        )

    def test_denegacion_queda_en_bitacora(self) -> None:
        _, auth = self._auth_for(Role.CLIENT)
        self.request("GET", "/api/v1/users", auth=auth)
        self.assertIn(("access_denied", "denied"), self.audit_actions())

    def test_health_es_publico(self) -> None:
        response = self.request("GET", "/api/v1/health")
        self.assertEqual(response.status, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_ruta_desconocida_y_metodo_no_permitido(self) -> None:
        self.assert_error(self.request("GET", "/api/v1/desconocido"), 404, "not_found")
        self.assert_error(self.request("GET", "/api/v1/auth/login"), 405, "method_not_allowed")


if __name__ == "__main__":
    unittest.main()
