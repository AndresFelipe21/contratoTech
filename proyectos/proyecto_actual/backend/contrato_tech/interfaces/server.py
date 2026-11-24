"""Servidor HTTP local (sin TLS propio; TLS en proxy inverso, TD-12).

Usa http.server de la biblioteca estandar. El servidor solo traduce sockets a
`Request`/`Response`; la logica esta en `interfaces/http_api.py`.
"""

from __future__ import annotations

import logging
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Mapping
from urllib.parse import parse_qs, urlsplit

from contrato_tech.config import MAX_REQUEST_BYTES
from contrato_tech.interfaces.http_api import Api, Request, Response, error_response

logger = logging.getLogger(__name__)


class _RequestRejected(Exception):
    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message


class _Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "ContratoTech/0.1"

    # -- metodos HTTP -------------------------------------------------------

    def do_GET(self) -> None:  # noqa: N802 - nombre exigido por la stdlib
        self._handle("GET")

    def do_POST(self) -> None:  # noqa: N802
        self._handle("POST")

    def do_PATCH(self) -> None:  # noqa: N802
        self._handle("PATCH")

    def do_PUT(self) -> None:  # noqa: N802
        self._handle("PUT")

    def do_DELETE(self) -> None:  # noqa: N802
        self._handle("DELETE")

    # -- traduccion ---------------------------------------------------------

    def _handle(self, method: str) -> None:
        server = self.server
        try:
            request = self._build_request(method, server.max_request_bytes)
        except _RequestRejected as rejected:
            self.close_connection = True
            self._write(
                error_response(rejected.status, rejected.code, rejected.message),
                extra_headers={"Connection": "close"},
            )
            return
        self._write(server.api.handle(request))

    def _build_request(self, method: str, max_bytes: int) -> Request:
        split = urlsplit(self.path)
        query = {
            key: values[0]
            for key, values in parse_qs(split.query, keep_blank_values=True).items()
        }
        headers = {name.lower(): value for name, value in self.headers.items()}
        cookies = self._parse_cookies(headers.get("cookie"))
        body = self._read_body(headers, max_bytes)
        return Request(
            method=method,
            path=split.path,
            query=query,
            headers=headers,
            body=body,
            cookies=cookies,
            client_ip=self.client_address[0] if self.client_address else None,
        )

    @staticmethod
    def _parse_cookies(raw: str | None) -> dict[str, str]:
        if not raw:
            return {}
        jar = SimpleCookie()
        try:
            jar.load(raw)
        except CookieError:
            return {}
        return {name: morsel.value for name, morsel in jar.items()}

    def _read_body(self, headers: Mapping[str, str], max_bytes: int) -> bytes:
        raw_length = headers.get("content-length")
        if not raw_length:
            return b""
        try:
            length = int(raw_length)
        except ValueError:
            raise _RequestRejected(
                400, "bad_request", "Cabecera Content-Length invalida."
            ) from None
        if length < 0 or length > max_bytes:
            raise _RequestRejected(
                400, "bad_request", "La solicitud excede el tamano permitido."
            )
        return self.rfile.read(length) if length else b""

    def _write(
        self, response: Response, *, extra_headers: Mapping[str, str] | None = None
    ) -> None:
        self.send_response(response.status)
        for name, value in response.headers.items():
            self.send_header(name, value)
        for name, value in (extra_headers or {}).items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(response.body)))
        self.end_headers()
        if self.command != "HEAD" and response.body:
            self.wfile.write(response.body)

    # -- registro sin datos sensibles ---------------------------------------

    def log_request(self, code: int | str = "-", size: int | str = "-") -> None:
        logger.info("%s %s -> %s", self.command, urlsplit(self.path).path, code)

    def log_message(self, format: str, *args) -> None:  # noqa: A002
        logger.debug("%s - %s", self.address_string(), format % args)

    def version_string(self) -> str:
        return self.server_version


class ContratoTechHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(
        self,
        server_address: tuple[str, int],
        api: Api,
        *,
        max_request_bytes: int = MAX_REQUEST_BYTES,
    ) -> None:
        self.api = api
        self.max_request_bytes = max_request_bytes
        super().__init__(server_address, _Handler)


def build_server(
    api: Api,
    host: str,
    port: int,
    *,
    max_request_bytes: int = MAX_REQUEST_BYTES,
) -> ContratoTechHTTPServer:
    return ContratoTechHTTPServer(
        (host, port), api, max_request_bytes=max_request_bytes
    )


def serve(
    api: Api,
    host: str,
    port: int,
    *,
    max_request_bytes: int = MAX_REQUEST_BYTES,
) -> None:
    server = build_server(api, host, port, max_request_bytes=max_request_bytes)
    logger.info("Servidor escuchando en http://%s:%s", host, server.server_address[1])
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        logger.info("Detencion solicitada por el usuario.")
    finally:
        server.server_close()
