"""Pruebas del servicio de archivos estaticos del frontend."""

from __future__ import annotations

import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

import _support
from _support import AppTestCase

from contrato_tech.interfaces.server import build_server


class StaticFilesTest(AppTestCase):
    def setUp(self) -> None:
        super().setUp()
        self._static_tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._static_tmp.cleanup)
        root = Path(self._static_tmp.name)
        (root / "index.html").write_text(
            "<!doctype html><title>ContratoTech</title>", encoding="utf-8"
        )
        (root / "css").mkdir()
        (root / "css" / "app.css").write_text("body{margin:0}", encoding="utf-8")
        (root / "js").mkdir()
        (root / "js" / "app.js").write_text("export const ok = true;", encoding="utf-8")
        (root / "notes.py").write_text("secreto = 1", encoding="utf-8")
        (root / "sub").mkdir()
        (root / "sub" / "index.html").write_text("sub", encoding="utf-8")

        self.server = build_server(
            self.app.api, "127.0.0.1", 0, static_dir=root
        )
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.addCleanup(self._stop)
        host, port = self.server.server_address[:2]
        self.base_url = f"http://{host}:{port}"

    def _stop(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=5)

    def _call(self, method: str, path: str):
        request = urllib.request.Request(self.base_url + path, method=method)
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                return response.status, dict(response.headers), response.read()
        except urllib.error.HTTPError as error:
            try:
                return error.code, dict(error.headers), error.read()
            finally:
                error.close()

    def test_raiz_entrega_index_con_cabeceras(self) -> None:
        status, headers, body = self._call("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("text/html", headers["Content-Type"])
        self.assertIn(b"ContratoTech", body)
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")
        self.assertIn("default-src 'self'", headers["Content-Security-Policy"])

    def test_recursos_estaticos_y_tipos(self) -> None:
        status, headers, body = self._call("GET", "/css/app.css")
        self.assertEqual(status, 200)
        self.assertIn("text/css", headers["Content-Type"])
        self.assertEqual(body, b"body{margin:0}")

        status, headers, body = self._call("GET", "/js/app.js")
        self.assertEqual(status, 200)
        self.assertIn("text/javascript", headers["Content-Type"])
        self.assertIn(b"ok = true", body)

    def test_index_de_subdirectorio(self) -> None:
        status, _, body = self._call("GET", "/sub/")
        self.assertEqual(status, 200)
        self.assertEqual(body, b"sub")

    def test_extension_no_permitida(self) -> None:
        status, _, body = self._call("GET", "/notes.py")
        self.assertEqual(status, 404)
        self.assertEqual(json.loads(body)["error"]["code"], "not_found")

    def test_ruta_fuera_de_la_raiz(self) -> None:
        for path in ("/../server.py", "/..%2f..%2fserver.py", "/%2e%2e/%2e%2e/x"):
            status, _, _ = self._call("GET", path)
            self.assertEqual(status, 404, path)

    def test_metodo_no_permitido_en_estaticos(self) -> None:
        status, headers, body = self._call("POST", "/")
        self.assertEqual(status, 405)
        self.assertEqual(headers.get("Allow"), "GET, HEAD")
        self.assertEqual(json.loads(body)["error"]["code"], "method_not_allowed")

    def test_la_api_sigue_disponible(self) -> None:
        status, headers, body = self._call("GET", "/api/v1/health")
        self.assertEqual(status, 200)
        self.assertIn("application/json", headers["Content-Type"])
        self.assertEqual(json.loads(body)["status"], "ok")

    def test_head_sin_cuerpo(self) -> None:
        status, headers, body = self._call("HEAD", "/")
        self.assertEqual(status, 200)
        self.assertEqual(body, b"")
        self.assertGreater(int(headers["Content-Length"]), 0)


if __name__ == "__main__":
    unittest.main()
