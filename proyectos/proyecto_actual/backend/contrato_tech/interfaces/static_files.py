"""Archivos estaticos del frontend servidos desde el mismo origen.

Solo entrega archivos de una lista cerrada de extensiones, sin listar
directorios y sin permitir rutas fuera de la raiz configurada. No contiene
logica de negocio: el frontend consume la API `/api/v1` del mismo servidor.
"""

from __future__ import annotations

from pathlib import Path
from urllib.parse import unquote

from contrato_tech.interfaces.http_api import Response, error_response

CONTENT_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".mjs": "text/javascript; charset=utf-8",
    ".svg": "image/svg+xml",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
    ".json": "application/json; charset=utf-8",
}

CONTENT_SECURITY_POLICY = (
    "default-src 'self'; "
    "base-uri 'none'; "
    "form-action 'self'; "
    "frame-ancestors 'none'; "
    "object-src 'none'; "
    "img-src 'self' data:; "
    "script-src 'self'; "
    "style-src 'self'; "
    "connect-src 'self'"
)

SECURITY_HEADERS = {
    "Cache-Control": "no-store",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "X-Frame-Options": "DENY",
    "Content-Security-Policy": CONTENT_SECURITY_POLICY,
}


class StaticFiles:
    """Entrega controlada de archivos estaticos bajo una raiz fija."""

    def __init__(self, root: Path | str) -> None:
        self._root = Path(root).resolve()

    @property
    def root(self) -> Path:
        return self._root

    def response_for(self, raw_path: str) -> Response:
        relative = self._safe_relative_path(raw_path)
        if relative is None:
            return self._not_found()

        candidate = (self._root / relative).resolve()
        try:
            candidate.relative_to(self._root)
        except ValueError:
            return self._not_found()

        if candidate.is_dir():
            candidate = candidate / "index.html"
        if not candidate.is_file():
            return self._not_found()

        content_type = CONTENT_TYPES.get(candidate.suffix.lower())
        if content_type is None:
            return self._not_found()

        body = candidate.read_bytes()
        headers = {"Content-Type": content_type, **SECURITY_HEADERS}
        return Response(status=200, body=body, headers=headers)

    @staticmethod
    def _safe_relative_path(raw_path: str) -> str | None:
        path = unquote(raw_path or "/")
        if "\x00" in path or "\\" in path:
            return None
        relative = path.lstrip("/")
        if not relative:
            return "index.html"
        parts = [part for part in relative.split("/") if part not in ("", ".")]
        if any(part == ".." for part in parts):
            return None
        return "/".join(parts)

    @staticmethod
    def _not_found() -> Response:
        return error_response(404, "not_found", "Recurso no encontrado.")
