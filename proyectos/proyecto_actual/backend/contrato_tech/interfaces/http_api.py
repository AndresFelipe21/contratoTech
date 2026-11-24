"""API JSON de los modulos de identidad, expediente y entregables (provisional).

Capa de interfaz: traduce HTTP a casos de uso, valida forma de la solicitud y
gestiona cookies, CSRF y errores. No contiene reglas de negocio.
Trazabilidad: RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-07, RF-13, RF-14,
DP-25, F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-22.1.
"""

from __future__ import annotations

import json
import logging
import re
from dataclasses import dataclass, field
from typing import Mapping
from urllib.parse import urlsplit

from contrato_tech.application.auth_service import AuthService, AuthenticatedSession
from contrato_tech.application.contract_service import ContractService
from contrato_tech.application.deliverable_service import DeliverableService
from contrato_tech.application.user_service import UserService
from contrato_tech.config import Settings
from contrato_tech.domain.identity import (
    AuthenticationError,
    BadRequestError,
    DomainError,
    ForbiddenError,
    INVALID_SESSION_MESSAGE,
    MethodNotAllowedError,
    NotFoundError,
    ValidationError,
    to_iso,
)
from contrato_tech.infrastructure.security import constant_time_equals

logger = logging.getLogger(__name__)

API_PREFIX = "/api/v1"
HEALTH_PATH = f"{API_PREFIX}/health"
LOGIN_PATH = f"{API_PREFIX}/auth/login"
LOGOUT_PATH = f"{API_PREFIX}/auth/logout"
ME_PATH = f"{API_PREFIX}/auth/me"
USERS_PATH = f"{API_PREFIX}/users"
USER_ITEM_PATTERN = re.compile(r"^/api/v1/users/(?P<user_id>[A-Za-z0-9_-]{1,64})$")

CONTRACTS_PATH = f"{API_PREFIX}/contracts"
_CONTRACT_ID = r"(?P<contract_id>[A-Za-z0-9_-]{1,64})"
CONTRACT_ITEM_PATTERN = re.compile(rf"^/api/v1/contracts/{_CONTRACT_ID}$")
CONTRACT_VERSIONS_PATTERN = re.compile(rf"^/api/v1/contracts/{_CONTRACT_ID}/versions$")
CONTRACT_VERSION_ITEM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})$"
)
CONTRACT_VERSION_ACTIVATE_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})/activate$"
)

_DELIVERABLE_ID = r"(?P<deliverable_id>[A-Za-z0-9_-]{1,64})"
_SUBMISSION_ID = r"(?P<submission_id>[A-Za-z0-9_-]{1,64})"
DELIVERABLES_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/deliverables$"
)
DELIVERABLE_ITEM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/deliverables/{_DELIVERABLE_ID}$"
)
DELIVERABLE_SUBMISSIONS_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/deliverables/{_DELIVERABLE_ID}/submissions$"
)
DELIVERABLE_DECISION_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/deliverables/{_DELIVERABLE_ID}"
    rf"/submissions/{_SUBMISSION_ID}/decision$"
)

MAX_LIST_LIMIT = 200
DEFAULT_LIST_LIMIT = 100

CSRF_HEADER = "x-csrf-token"
ORIGIN_NOT_ALLOWED_CODE = "origin_not_allowed"

SECURITY_HEADERS = {
    "Cache-Control": "no-store",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
}


@dataclass(frozen=True)
class Request:
    method: str
    path: str
    query: Mapping[str, str] = field(default_factory=dict)
    headers: Mapping[str, str] = field(default_factory=dict)
    body: bytes = b""
    cookies: Mapping[str, str] = field(default_factory=dict)
    client_ip: str | None = None

    def header(self, name: str) -> str | None:
        return self.headers.get(name.lower())


@dataclass(frozen=True)
class Response:
    status: int
    body: bytes
    headers: Mapping[str, str] = field(default_factory=dict)

    def json(self) -> dict:
        return json.loads(self.body.decode("utf-8")) if self.body else {}


def _json_response(
    status: int, payload: Mapping[str, object], headers: Mapping[str, str] | None = None
) -> Response:
    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    merged = {
        "Content-Type": "application/json; charset=utf-8",
        **SECURITY_HEADERS,
        **(headers or {}),
    }
    return Response(status=status, body=body, headers=merged)


def error_response(status: int, code: str, message: str) -> Response:
    return _json_response(status, {"error": {"code": code, "message": message}})


class Api:
    def __init__(
        self,
        *,
        auth: AuthService,
        users: UserService,
        settings: Settings,
        contracts: ContractService | None = None,
        deliverables: DeliverableService | None = None,
    ) -> None:
        self._auth = auth
        self._users = users
        self._settings = settings
        #: Opcionales para composiciones parciales (pruebas de otros modulos).
        self._contracts = contracts
        self._deliverables = deliverables

    # -- punto de entrada ---------------------------------------------------

    def handle(self, request: Request) -> Response:
        try:
            return self._dispatch(request)
        except DomainError as exc:
            return error_response(exc.status, exc.code, exc.message)
        except Exception:  # noqa: BLE001 - no se filtran detalles internos
            logger.exception("Error no controlado en la API")
            return error_response(500, "internal_error", "Error interno del servidor.")

    def _dispatch(self, request: Request) -> Response:
        method = (request.method or "").upper()
        path = self._normalize_path(request.path)

        if path == HEALTH_PATH:
            self._ensure_method(method, {"GET"})
            return self._health()

        if path == LOGIN_PATH:
            self._ensure_method(method, {"POST"})
            return self._login(request)

        if path == LOGOUT_PATH:
            self._ensure_method(method, {"POST"})
            return self._logout(request)

        if path == ME_PATH:
            self._ensure_method(method, {"GET"})
            return self._me(request)

        if path == USERS_PATH:
            if method == "GET":
                return self._list_users(request)
            if method == "POST":
                return self._create_user(request)
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = USER_ITEM_PATTERN.match(path)
        if match:
            if method == "PATCH":
                return self._update_user(request, match.group("user_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        if path == CONTRACTS_PATH:
            if method == "GET":
                return self._list_contracts(request)
            if method == "POST":
                return self._create_contract(request)
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = CONTRACT_VERSION_ACTIVATE_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._activate_version(
                request, match.group("contract_id"), int(match.group("number"))
            )

        match = CONTRACT_VERSION_ITEM_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"GET"})
            return self._get_version(
                request, match.group("contract_id"), int(match.group("number"))
            )

        match = DELIVERABLE_DECISION_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._decide_submission(
                request,
                match.group("contract_id"),
                match.group("deliverable_id"),
                match.group("submission_id"),
            )

        match = DELIVERABLE_SUBMISSIONS_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_submissions(
                    request,
                    match.group("contract_id"),
                    match.group("deliverable_id"),
                )
            if method == "POST":
                return self._submit_deliverable(
                    request,
                    match.group("contract_id"),
                    match.group("deliverable_id"),
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = DELIVERABLE_ITEM_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._get_deliverable(
                    request,
                    match.group("contract_id"),
                    match.group("deliverable_id"),
                )
            if method == "PATCH":
                return self._patch_deliverable(
                    request,
                    match.group("contract_id"),
                    match.group("deliverable_id"),
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = DELIVERABLES_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_deliverables(request, match.group("contract_id"))
            if method == "POST":
                return self._create_deliverable(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = CONTRACT_VERSIONS_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_versions(request, match.group("contract_id"))
            if method == "POST":
                return self._create_version(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = CONTRACT_ITEM_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._get_contract(request, match.group("contract_id"))
            if method == "PATCH":
                return self._patch_contract(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        raise NotFoundError("Recurso no encontrado.")

    # -- endpoints ----------------------------------------------------------

    def _health(self) -> Response:
        return _json_response(
            200,
            {
                "status": "ok",
                "modules": ["identity", "contracts", "deliverables"],
                "version": "0.3-provisional",
            },
        )

    def _login(self, request: Request) -> Response:
        self._require_same_origin(request)
        data = self._json_body(request)
        auth = self._auth.login(
            data.get("email"),
            data.get("password"),
            ip=request.client_ip,
            user_agent=request.header("user-agent"),
        )
        return self._session_response(
            200,
            auth,
            {"user": auth.user.public_dict(), "csrf_token": auth.csrf_token},
        )

    def _logout(self, request: Request) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        self._auth.logout(auth.token)
        return _json_response(
            200,
            {"status": "logged_out"},
            {"Set-Cookie": self._session_cookie("", max_age=0)},
        )

    def _me(self, request: Request) -> Response:
        auth = self._require_auth(request)
        return _json_response(
            200,
            {
                "user": auth.user.public_dict(),
                "csrf_token": auth.csrf_token,
                "session": {
                    "idle_expires_at": to_iso(auth.session.idle_expires_at),
                    "absolute_expires_at": to_iso(auth.session.absolute_expires_at),
                },
            },
        )

    def _list_users(self, request: Request) -> Response:
        auth = self._require_auth(request)
        limit = self._int_query(request, "limit", DEFAULT_LIST_LIMIT, 1, MAX_LIST_LIMIT)
        offset = self._int_query(request, "offset", 0, 0, 1_000_000)
        users, total = self._users.list_users(auth, limit=limit, offset=offset)
        return _json_response(
            200,
            {
                "users": [user.public_dict() for user in users],
                "count": len(users),
                "total": total,
            },
        )

    def _create_user(self, request: Request) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"email", "display_name", "password", "role"}
        )
        user = self._users.create_user(
            auth,
            email=data.get("email"),
            display_name=data.get("display_name"),
            password=data.get("password"),
            role=data.get("role"),
        )
        return _json_response(
            201,
            {"user": user.public_dict()},
            {"Location": f"{USERS_PATH}/{user.id}"},
        )

    def _update_user(self, request: Request, user_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"role", "status"})
        user = self._users.update_user(
            auth, user_id, role=data.get("role"), status=data.get("status")
        )
        return _json_response(200, {"user": user.public_dict()})

    # -- contratos (modulo 2) -----------------------------------------------

    def _contracts_service(self) -> ContractService:
        if self._contracts is None:
            raise NotFoundError("Recurso no encontrado.")
        return self._contracts

    def _list_contracts(self, request: Request) -> Response:
        auth = self._require_auth(request)
        limit = self._int_query(request, "limit", DEFAULT_LIST_LIMIT, 1, MAX_LIST_LIMIT)
        offset = self._int_query(request, "offset", 0, 0, 1_000_000)
        contracts, total = self._contracts_service().list_contracts(
            auth, limit=limit, offset=offset
        )
        return _json_response(
            200,
            {
                "contracts": [contract.public_dict() for contract in contracts],
                "count": len(contracts),
                "total": total,
            },
        )

    def _create_contract(self, request: Request) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"title", "scope_summary", "content", "parties", "members"}
        )
        detail = self._contracts_service().create_contract(
            auth,
            title=data.get("title"),
            scope_summary=data.get("scope_summary"),
            content=data.get("content"),
            parties=data.get("parties"),
            members=data.get("members"),
        )
        return _json_response(
            201,
            {"contract": detail.public_dict()},
            {"Location": f"{CONTRACTS_PATH}/{detail.contract.id}"},
        )

    def _get_contract(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        detail = self._contracts_service().get_contract(auth, contract_id)
        return _json_response(200, {"contract": detail.public_dict()})

    def _patch_contract(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"title", "status"})
        detail = self._contracts_service().update_contract(
            auth, contract_id, title=data.get("title"), status=data.get("status")
        )
        return _json_response(200, {"contract": detail.public_dict()})

    def _list_versions(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        versions = self._contracts_service().list_versions(auth, contract_id)
        return _json_response(
            200,
            {
                "versions": [version.public_dict() for version in versions],
                "count": len(versions),
            },
        )

    def _create_version(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"change_reason", "title", "scope_summary", "content"}
        )
        version = self._contracts_service().create_version(
            auth,
            contract_id,
            change_reason=data.get("change_reason"),
            title=data.get("title"),
            scope_summary=data.get("scope_summary"),
            content=data.get("content"),
        )
        return _json_response(
            201,
            {"version": version.public_dict()},
            {
                "Location": (
                    f"{CONTRACTS_PATH}/{contract_id}/versions/{version.version_number}"
                )
            },
        )

    def _get_version(
        self, request: Request, contract_id: str, number: int
    ) -> Response:
        auth = self._require_auth(request)
        version = self._contracts_service().get_version(auth, contract_id, number)
        return _json_response(200, {"version": version.public_dict()})

    def _activate_version(
        self, request: Request, contract_id: str, number: int
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        detail, version = self._contracts_service().activate_version(
            auth, contract_id, number
        )
        return _json_response(
            200,
            {"contract": detail.public_dict(), "version": version.public_dict()},
        )

    # -- entregables (modulo 3) ---------------------------------------------

    def _deliverables_service(self) -> DeliverableService:
        if self._deliverables is None:
            raise NotFoundError("Recurso no encontrado.")
        return self._deliverables

    def _deliverable_payload(self, deliverable) -> dict[str, object]:
        return {"deliverable": self._deliverables_service().public(deliverable)}

    def _list_deliverables(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        service = self._deliverables_service()
        deliverables = service.list_deliverables(auth, contract_id)
        return _json_response(
            200,
            {
                "deliverables": [service.public(item) for item in deliverables],
                "count": len(deliverables),
            },
        )

    def _create_deliverable(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data,
            {
                "contract_version_number",
                "title",
                "description",
                "acceptance_criteria",
                "due_date",
            },
        )
        deliverable = self._deliverables_service().create_deliverable(
            auth,
            contract_id,
            contract_version_number=data.get("contract_version_number"),
            title=data.get("title"),
            description=data.get("description"),
            acceptance_criteria=data.get("acceptance_criteria"),
            due_date=data.get("due_date"),
        )
        return _json_response(
            201,
            self._deliverable_payload(deliverable),
            {"Location": f"{CONTRACTS_PATH}/{contract_id}/deliverables/{deliverable.id}"},
        )

    def _get_deliverable(
        self, request: Request, contract_id: str, deliverable_id: str
    ) -> Response:
        auth = self._require_auth(request)
        deliverable = self._deliverables_service().get_deliverable(
            auth, contract_id, deliverable_id
        )
        return _json_response(200, self._deliverable_payload(deliverable))

    def _patch_deliverable(
        self, request: Request, contract_id: str, deliverable_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"title", "description", "acceptance_criteria", "due_date"}
        )
        changes = {
            name: data[name]
            for name in ("title", "description", "acceptance_criteria", "due_date")
            if name in data
        }
        deliverable = self._deliverables_service().update_deliverable(
            auth, contract_id, deliverable_id, **changes
        )
        return _json_response(200, self._deliverable_payload(deliverable))

    def _submit_deliverable(
        self, request: Request, contract_id: str, deliverable_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"evidence_note"})
        submission = self._deliverables_service().submit_deliverable(
            auth,
            contract_id,
            deliverable_id,
            evidence_note=data.get("evidence_note"),
        )
        return _json_response(
            201,
            {"submission": submission.public_dict()},
            {
                "Location": (
                    f"{CONTRACTS_PATH}/{contract_id}/deliverables/{deliverable_id}"
                    f"/submissions/{submission.id}"
                )
            },
        )

    def _list_submissions(
        self, request: Request, contract_id: str, deliverable_id: str
    ) -> Response:
        auth = self._require_auth(request)
        pairs = self._deliverables_service().list_submissions(
            auth, contract_id, deliverable_id
        )
        items = []
        for submission, decision in pairs:
            payload = submission.public_dict()
            payload["decision"] = decision.public_dict() if decision else None
            items.append(payload)
        return _json_response(
            200, {"submissions": items, "count": len(items)}
        )

    def _decide_submission(
        self,
        request: Request,
        contract_id: str,
        deliverable_id: str,
        submission_id: str,
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"decision", "observations"})
        deliverable, submission, decision = (
            self._deliverables_service().decide_submission(
                auth,
                contract_id,
                deliverable_id,
                submission_id,
                decision=data.get("decision"),
                observations=data.get("observations"),
            )
        )
        return _json_response(
            200,
            {
                "deliverable": self._deliverables_service().public(deliverable),
                "submission": submission.public_dict(),
                "decision": decision.public_dict(),
            },
        )

    # -- autenticacion, CSRF y cookies --------------------------------------

    def _require_auth(self, request: Request) -> AuthenticatedSession:
        token = request.cookies.get(self._settings.cookie_name)
        if not token:
            raise AuthenticationError(INVALID_SESSION_MESSAGE)
        return self._auth.authenticate(token)

    def _require_csrf(self, request: Request, auth: AuthenticatedSession) -> None:
        provided = request.header(CSRF_HEADER)
        if not provided or not constant_time_equals(provided, auth.csrf_token):
            raise ForbiddenError(
                "Token CSRF ausente o invalido.", code="csrf_invalid"
            )

    # -- origen permitido en el login (VP-S-01) -----------------------------

    def _allowed_origins(self) -> set[str]:
        allowed = set(self._settings.allowed_origins)
        host = (self._settings.host or "").strip().lower()
        port = self._settings.port
        names = {host, "127.0.0.1", "localhost", "::1"}
        for name in names:
            if not name:
                continue
            netloc = f"[{name}]" if ":" in name else name
            allowed.add(f"http://{netloc}:{port}")
            allowed.add(f"https://{netloc}:{port}")
            if port == 80:
                allowed.add(f"http://{netloc}")
            if port == 443:
                allowed.add(f"https://{netloc}")
        return allowed

    def _require_same_origin(self, request: Request) -> None:
        """Rechaza un login iniciado desde otro sitio (CSRF de login).

        Residual documentado: los clientes que no son navegador no envian
        `Origin` ni `Referer`; en ese caso se permite la solicitud.
        """
        allowed = self._allowed_origins()
        origin = request.header("origin")
        referer = request.header("referer")
        origin_value = origin.strip().lower().rstrip("/") if origin else None
        referer_value = None
        if referer:
            parts = urlsplit(referer.strip())
            if parts.scheme and parts.netloc:
                referer_value = f"{parts.scheme}://{parts.netloc}".lower()

        if origin_value is not None and origin_value not in allowed:
            raise ForbiddenError(
                "Origen no permitido para el inicio de sesion.",
                code=ORIGIN_NOT_ALLOWED_CODE,
            )
        if referer_value is not None and referer_value not in allowed:
            raise ForbiddenError(
                "Origen no permitido para el inicio de sesion.",
                code=ORIGIN_NOT_ALLOWED_CODE,
            )

    def _session_cookie(self, token: str, *, max_age: int | None) -> str:
        parts = [
            f"{self._settings.cookie_name}={token}",
            "Path=/",
            "HttpOnly",
            "SameSite=Strict",
        ]
        if max_age is not None:
            parts.append(f"Max-Age={max_age}")
        if self._settings.secure_cookie_enabled():
            parts.append("Secure")
        return "; ".join(parts)

    def _session_response(
        self,
        status: int,
        auth: AuthenticatedSession,
        payload: Mapping[str, object],
    ) -> Response:
        max_age = int(self._settings.session_absolute.total_seconds())
        return _json_response(
            status,
            payload,
            {"Set-Cookie": self._session_cookie(auth.token, max_age=max_age)},
        )

    # -- utilidades de solicitud --------------------------------------------

    def _json_body(self, request: Request) -> dict:
        if not request.body:
            return {}
        if len(request.body) > self._settings.max_request_bytes:
            raise BadRequestError("La solicitud excede el tamano permitido.")
        try:
            data = json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise BadRequestError("El cuerpo de la solicitud no es JSON valido.") from None
        if not isinstance(data, dict):
            raise BadRequestError("El cuerpo de la solicitud debe ser un objeto JSON.")
        return data

    def _reject_unknown_fields(self, data: Mapping[str, object], allowed: set[str]) -> None:
        unknown = sorted(set(data) - allowed)
        if unknown:
            raise ValidationError(
                "Campos no permitidos: " + ", ".join(unknown)
            )

    def _int_query(
        self, request: Request, name: str, default: int, minimum: int, maximum: int
    ) -> int:
        raw = request.query.get(name)
        if raw is None or raw == "":
            return default
        try:
            value = int(raw)
        except (TypeError, ValueError):
            raise ValidationError(f"El parametro {name} debe ser un numero entero.") from None
        if not minimum <= value <= maximum:
            raise ValidationError(
                f"El parametro {name} debe estar entre {minimum} y {maximum}."
            )
        return value

    def _ensure_method(self, method: str, allowed: set[str]) -> None:
        if method not in allowed:
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

    def _normalize_path(self, raw: str) -> str:
        path = (raw or "/").split("?", 1)[0]
        if not path.startswith("/"):
            path = "/" + path
        if len(path) > 1:
            path = path.rstrip("/")
        return path

