"""Prueba de humo HTTP con el servidor real en un hilo (sin dependencias)."""

from __future__ import annotations

import json
import threading
import unittest
import urllib.error
import urllib.request

import _support
from _support import ADMIN_EMAIL, ADMIN_PASSWORD, USER_PASSWORD, AppTestCase

from contrato_tech.interfaces.server import build_server


class HttpSmokeTest(AppTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.server = build_server(self.app.api, "127.0.0.1", 0)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self._stop)
        host, port = self.server.server_address[:2]
        self.base_url = f"http://{host}:{port}"

    def _stop(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def _call(self, method: str, path: str, *, body=None, headers=None):
        data = json.dumps(body).encode("utf-8") if body is not None else None
        request = urllib.request.Request(
            self.base_url + path,
            data=data,
            method=method,
            headers={"Content-Type": "application/json", **(headers or {})},
        )
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                return response.status, dict(response.headers), response.read()
        except urllib.error.HTTPError as error:
            try:
                return error.code, dict(error.headers), error.read()
            finally:
                error.close()

    def test_salud_y_flujo_de_login(self) -> None:
        status, _, body = self._call("GET", "/api/v1/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["status"], "ok")

        status, headers, body = self._call(
            "POST",
            "/api/v1/auth/login",
            body={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD},
        )
        self.assertEqual(status, 200)
        payload = json.loads(body)
        cookie_header = headers.get("Set-Cookie", "")
        self.assertIn("contratotech_session=", cookie_header)
        session_cookie = cookie_header.split(";", 1)[0]

        status, _, body = self._call(
            "GET", "/api/v1/auth/me", headers={"Cookie": session_cookie}
        )
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["user"]["email"], ADMIN_EMAIL)

        new_user = {
            "email": "http@contrato.test",
            "display_name": "Usuario HTTP",
            "password": USER_PASSWORD,
            "role": "AC-02",
        }
        status, _, body = self._call(
            "POST", "/api/v1/users", body=new_user, headers={"Cookie": session_cookie}
        )
        self.assertEqual(status, 403)
        self.assertEqual(json.loads(body)["error"]["code"], "csrf_invalid")

        status, _, body = self._call(
            "POST",
            "/api/v1/users",
            body=new_user,
            headers={
                "Cookie": session_cookie,
                "X-CSRF-Token": payload["csrf_token"],
            },
        )
        self.assertEqual(status, 201)
        self.assertEqual(json.loads(body)["user"]["email"], "http@contrato.test")


if __name__ == "__main__":
    unittest.main()
