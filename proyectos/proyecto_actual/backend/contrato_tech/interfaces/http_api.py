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
import threading
import time
from collections import deque
from dataclasses import dataclass, field
from typing import Mapping
from urllib.parse import urlsplit

from contrato_tech.application.auth_service import AuthService, AuthenticatedSession
from contrato_tech.application.contract_pdf import render_contract_pdf
from contrato_tech.application.contract_service import ContractService
from contrato_tech.application.deliverable_service import DeliverableService
from contrato_tech.application.legal_service import LegalService
from contrato_tech.application.payment_service import (
    UNSET as PAYMENT_UNSET,
    PaymentService,
)
from contrato_tech.application.user_service import UserService
from contrato_tech.application.warranty_service import UNSET as WARRANTY_UNSET
from contrato_tech.application.warranty_service import WarrantyService
from contrato_tech.config import Settings
from contrato_tech.domain.contracts import CLAUSE_CATALOG
from contrato_tech.domain.legal import LEGAL_NOTICES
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
REGISTER_PATH = f"{API_PREFIX}/auth/register"
LOGOUT_PATH = f"{API_PREFIX}/auth/logout"
ME_PATH = f"{API_PREFIX}/auth/me"
ME_EXPORT_PATH = f"{API_PREFIX}/auth/me/export"
LEGAL_NOTICES_PATH = f"{API_PREFIX}/legal/notices"
AUDIT_VERIFY_PATH = f"{API_PREFIX}/audit/verify"
PQRS_PATH = f"{API_PREFIX}/pqrs"
PQRS_ITEM_PATTERN = re.compile(r"^/api/v1/pqrs/(?P<ticket_id>[A-Za-z0-9_-]{1,64})$")
USERS_PATH = f"{API_PREFIX}/users"
USER_ITEM_PATTERN = re.compile(r"^/api/v1/users/(?P<user_id>[A-Za-z0-9_-]{1,64})$")

CONTRACTS_PATH = f"{API_PREFIX}/contracts"
CONTRACT_CLAUSES_PATH = f"{API_PREFIX}/contracts/clauses"
_CONTRACT_ID = r"(?P<contract_id>[A-Za-z0-9_-]{1,64})"
CONTRACT_ITEM_PATTERN = re.compile(rf"^/api/v1/contracts/{_CONTRACT_ID}$")
CONTRACT_PDF_PATTERN = re.compile(rf"^/api/v1/contracts/{_CONTRACT_ID}/pdf$")
CONTRACT_LEGAL_CHECK_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/legal-check$"
)
CONTRACT_VERSIONS_PATTERN = re.compile(rf"^/api/v1/contracts/{_CONTRACT_ID}/versions$")
CONTRACT_VERSION_ITEM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})$"
)
CONTRACT_VERSION_ACTIVATE_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})/activate$"
)
CONTRACT_VERSION_SIGN_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})/sign$"
)
CONTRACT_VERSION_SIGNATURES_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/versions/(?P<number>[0-9]{{1,9}})/signatures$"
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

_INSTALLMENT_ID = r"(?P<installment_id>[A-Za-z0-9_-]{1,64})"
PAYMENTS_OVERVIEW_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments$"
)
PAYMENT_PLAN_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments/plan$"
)
PAYMENT_INSTALLMENTS_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments/installments$"
)
PAYMENT_INSTALLMENT_ITEM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments/installments/{_INSTALLMENT_ID}$"
)
PAYMENT_INSTALLMENT_REPORT_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments/installments/{_INSTALLMENT_ID}/report$"
)
PAYMENT_INSTALLMENT_CONFIRM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/payments/installments/{_INSTALLMENT_ID}/confirm$"
)

_WARRANTY_ID = r"(?P<warranty_id>[A-Za-z0-9_-]{1,64})"
_DEFECT_ID = r"(?P<defect_id>[A-Za-z0-9_-]{1,64})"
WARRANTIES_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/warranties$"
)
WARRANTY_ITEM_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/warranties/{_WARRANTY_ID}$"
)
WARRANTY_DEFECTS_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/warranties/{_WARRANTY_ID}/defects$"
)
WARRANTY_DEFECT_CORRECTIONS_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/warranties/{_WARRANTY_ID}"
    rf"/defects/{_DEFECT_ID}/corrections$"
)
WARRANTY_DEFECT_VERIFY_PATTERN = re.compile(
    rf"^/api/v1/contracts/{_CONTRACT_ID}/warranties/{_WARRANTY_ID}"
    rf"/defects/{_DEFECT_ID}/verify$"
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


class _IpRateLimiter:
    """Limitador ligero en memoria por IP y ruta (ventana deslizante)."""

    def __init__(self, *, max_requests: int = 30, window_seconds: float = 60.0) -> None:
        self._max = max_requests
        self._window = window_seconds
        self._hits: dict[tuple[str, str], deque[float]] = {}
        self._lock = threading.Lock()

    def allow(self, ip: str, bucket: str) -> bool:
        now = time.monotonic()
        key = (ip, bucket)
        with self._lock:
            entries = self._hits.setdefault(key, deque())
            cutoff = now - self._window
            while entries and entries[0] < cutoff:
                entries.popleft()
            if len(entries) >= self._max:
                return False
            entries.append(now)
            return True


class Api:
    def __init__(
        self,
        *,
        auth: AuthService,
        users: UserService,
        settings: Settings,
        contracts: ContractService | None = None,
        deliverables: DeliverableService | None = None,
        legal: LegalService | None = None,
        payments: PaymentService | None = None,
        warranties: WarrantyService | None = None,
    ) -> None:
        self._auth = auth
        self._users = users
        self._settings = settings
        #: Opcionales para composiciones parciales (pruebas de otros modulos).
        self._contracts = contracts
        self._deliverables = deliverables
        self._legal = legal
        self._payments = payments
        self._warranties = warranties
        self._rate_limiter = _IpRateLimiter()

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

        if path == LEGAL_NOTICES_PATH:
            self._ensure_method(method, {"GET"})
            return self._legal_notices()

        if path == LOGIN_PATH:
            self._ensure_method(method, {"POST"})
            return self._login(request)

        if path == REGISTER_PATH:
            self._ensure_method(method, {"POST"})
            return self._register(request)

        if path == LOGOUT_PATH:
            self._ensure_method(method, {"POST"})
            return self._logout(request)

        if path == ME_PATH:
            if method == "GET":
                return self._me(request)
            if method == "PATCH":
                return self._patch_me(request)
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        if path == ME_EXPORT_PATH:
            self._ensure_method(method, {"GET"})
            return self._export_me(request)

        if path == AUDIT_VERIFY_PATH:
            self._ensure_method(method, {"GET"})
            return self._verify_audit(request)

        if path == PQRS_PATH:
            if method == "GET":
                return self._list_pqrs(request)
            if method == "POST":
                return self._create_pqrs(request)
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = PQRS_ITEM_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._get_pqrs(request, match.group("ticket_id"))
            if method == "PATCH":
                return self._patch_pqrs(request, match.group("ticket_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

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

        match = CONTRACT_VERSION_SIGN_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._sign_version(
                request, match.group("contract_id"), int(match.group("number"))
            )

        match = CONTRACT_VERSION_SIGNATURES_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"GET"})
            return self._list_version_signatures(
                request, match.group("contract_id"), int(match.group("number"))
            )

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

        match = WARRANTY_DEFECT_VERIFY_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._verify_defect_correction(
                request,
                match.group("contract_id"),
                match.group("warranty_id"),
                match.group("defect_id"),
            )

        match = WARRANTY_DEFECT_CORRECTIONS_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_defect_corrections(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                    match.group("defect_id"),
                )
            if method == "POST":
                return self._add_defect_correction(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                    match.group("defect_id"),
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = WARRANTY_DEFECTS_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_warranty_defects(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                )
            if method == "POST":
                return self._report_warranty_defect(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = WARRANTY_ITEM_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._get_warranty(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                )
            if method == "PATCH":
                return self._patch_warranty(
                    request,
                    match.group("contract_id"),
                    match.group("warranty_id"),
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = WARRANTIES_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_warranties(request, match.group("contract_id"))
            if method == "POST":
                return self._create_warranty(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = PAYMENT_INSTALLMENT_REPORT_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._report_payment_installment(
                request, match.group("contract_id"), match.group("installment_id")
            )

        match = PAYMENT_INSTALLMENT_CONFIRM_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._confirm_payment_installment(
                request, match.group("contract_id"), match.group("installment_id")
            )

        match = PAYMENT_INSTALLMENT_ITEM_PATTERN.match(path)
        if match:
            if method == "PATCH":
                return self._patch_payment_installment(
                    request, match.group("contract_id"), match.group("installment_id")
                )
            if method == "DELETE":
                return self._delete_payment_installment(
                    request, match.group("contract_id"), match.group("installment_id")
                )
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        match = PAYMENT_INSTALLMENTS_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"POST"})
            return self._create_payment_installment(request, match.group("contract_id"))

        match = PAYMENT_PLAN_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"PUT"})
            return self._put_payment_plan(request, match.group("contract_id"))

        match = PAYMENTS_OVERVIEW_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"GET"})
            return self._get_payments(request, match.group("contract_id"))

        match = CONTRACT_VERSIONS_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._list_versions(request, match.group("contract_id"))
            if method == "POST":
                return self._create_version(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        if path == CONTRACT_CLAUSES_PATH:
            self._ensure_method(method, {"GET"})
            return self._list_clauses(request)

        match = CONTRACT_LEGAL_CHECK_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"GET"})
            return self._legal_check(request, match.group("contract_id"))

        match = CONTRACT_PDF_PATTERN.match(path)
        if match:
            self._ensure_method(method, {"GET"})
            return self._download_contract_pdf(request, match.group("contract_id"))

        match = CONTRACT_ITEM_PATTERN.match(path)
        if match:
            if method == "GET":
                return self._get_contract(request, match.group("contract_id"))
            if method == "PATCH":
                return self._patch_contract(request, match.group("contract_id"))
            if method == "DELETE":
                return self._delete_contract(request, match.group("contract_id"))
            raise MethodNotAllowedError("Metodo no permitido para este recurso.")

        raise NotFoundError("Recurso no encontrado.")

    # -- endpoints ----------------------------------------------------------

    def _health(self) -> Response:
        db_ok = True
        db = getattr(self._auth, "_db", None)
        if db is not None:
            try:
                with db.connect() as connection:
                    connection.execute("SELECT 1").fetchone()
            except Exception:  # noqa: BLE001
                db_ok = False
        modules = ["identity"]
        if self._contracts is not None:
            modules.append("contracts")
        if self._deliverables is not None:
            modules.append("deliverables")
        if self._legal is not None:
            modules.append("legal")
        if self._payments is not None:
            modules.append("payments")
        if self._warranties is not None:
            modules.append("warranties")
        return _json_response(
            200 if db_ok else 503,
            {
                "status": "ok" if db_ok else "degraded",
                "database": "ok" if db_ok else "error",
                "modules": modules,
                "version": "0.7-provisional",
            },
        )

    def _enforce_rate_limit(self, request: Request, bucket: str) -> Response | None:
        if request.client_ip and not self._rate_limiter.allow(request.client_ip, bucket):
            return error_response(
                429,
                "rate_limit_exceeded",
                "Demasiadas solicitudes desde esta direccion. Intente de nuevo en un minuto.",
            )
        return None

    def _login(self, request: Request) -> Response:
        self._require_same_origin(request)
        limited = self._enforce_rate_limit(request, "login")
        if limited is not None:
            return limited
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

    def _register(self, request: Request) -> Response:
        self._require_same_origin(request)
        limited = self._enforce_rate_limit(request, "register")
        if limited is not None:
            return limited
        data = self._json_body(request)
        privacy_accepted = data.get("privacy_accepted")
        if privacy_accepted is False:
            raise ValidationError(
                "Debe aceptar la Politica de Tratamiento de Datos Personales para registrarse."
            )
        user = self._users.register_user(
            email=data.get("email"),
            display_name=data.get("display_name"),
            password=data.get("password"),
            role=data.get("role"),
        )
        if self._legal is not None and privacy_accepted is True:
            self._legal.record_privacy_consent(
                user_id=user.id,
                ip=request.client_ip,
                user_agent=request.header("user-agent"),
            )
        auth = self._auth.login(
            user.email,
            data.get("password"),
            ip=request.client_ip,
            user_agent=request.header("user-agent"),
        )
        return self._session_response(
            201,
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

    def _delete_contract(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        self._contracts_service().delete_contract(auth, contract_id)
        return _json_response(200, {"status": "deleted", "id": contract_id})

    def _list_clauses(self, request: Request) -> Response:
        self._require_auth(request)
        return _json_response(200, {"clauses": list(CLAUSE_CATALOG)})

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

    # -- cumplimiento normativo, firma electronica y PQRS (modulo 4) --------

    def _legal_service(self) -> LegalService:
        if self._legal is None:
            raise NotFoundError("Recurso no encontrado.")
        return self._legal

    # -- pagos contractuales (modulo 5) -------------------------------------

    def _payments_service(self) -> PaymentService:
        if self._payments is None:
            raise NotFoundError("Recurso no encontrado.")
        return self._payments

    def _get_payments(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        return _json_response(200, self._payments_service().get_overview(auth, contract_id))

    def _put_payment_plan(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"total_amount", "currency", "payment_terms"})
        overview = self._payments_service().upsert_plan(
            auth,
            contract_id,
            total_amount=data.get("total_amount"),
            currency=data.get("currency"),
            payment_terms=data.get("payment_terms"),
        )
        return _json_response(200, overview)

    def _create_payment_installment(
        self, request: Request, contract_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"kind", "title", "amount", "due_date", "deliverable_id"}
        )
        installment = self._payments_service().create_installment(
            auth,
            contract_id,
            kind=data.get("kind"),
            title=data.get("title"),
            amount=data.get("amount"),
            due_date=data.get("due_date"),
            deliverable_id=data.get("deliverable_id"),
        )
        return _json_response(
            201,
            {"installment": installment},
            {
                "Location": (
                    f"{CONTRACTS_PATH}/{contract_id}/payments/installments/{installment['id']}"
                )
            },
        )

    def _patch_payment_installment(
        self, request: Request, contract_id: str, installment_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"kind", "title", "amount", "due_date", "deliverable_id"}
        )
        installment = self._payments_service().update_installment(
            auth,
            contract_id,
            installment_id,
            kind=data.get("kind", PAYMENT_UNSET),
            title=data.get("title", PAYMENT_UNSET),
            amount=data.get("amount", PAYMENT_UNSET),
            due_date=data.get("due_date", PAYMENT_UNSET),
            deliverable_id=data.get("deliverable_id", PAYMENT_UNSET),
        )
        return _json_response(200, {"installment": installment})

    def _delete_payment_installment(
        self, request: Request, contract_id: str, installment_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        self._payments_service().delete_installment(auth, contract_id, installment_id)
        return _json_response(200, {"status": "deleted", "id": installment_id})

    def _report_payment_installment(
        self, request: Request, contract_id: str, installment_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"payment_reference", "payment_method", "paid_at_date", "note"}
        )
        installment = self._payments_service().report_installment(
            auth,
            contract_id,
            installment_id,
            payment_reference=data.get("payment_reference"),
            payment_method=data.get("payment_method"),
            paid_at_date=data.get("paid_at_date"),
            note=data.get("note"),
        )
        return _json_response(200, {"installment": installment})

    def _confirm_payment_installment(
        self, request: Request, contract_id: str, installment_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"action", "note"})
        installment = self._payments_service().confirm_installment(
            auth,
            contract_id,
            installment_id,
            action=data.get("action"),
            note=data.get("note"),
        )
        return _json_response(200, {"installment": installment})

    def _legal_notices(self) -> Response:
        return _json_response(200, {"notices": LEGAL_NOTICES})

    def _patch_me(self, request: Request) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"display_name"})
        updated = self._legal_service().update_own_profile(
            auth, display_name=data.get("display_name")
        )
        return _json_response(200, {"user": updated.public_dict()})

    def _export_me(self, request: Request) -> Response:
        auth = self._require_auth(request)
        payload = self._legal_service().export_personal_data(auth)
        return _json_response(200, payload)

    def _legal_check(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        report = self._legal_service().check_contract_compliance(auth, contract_id)
        return _json_response(200, report)

    def _download_contract_pdf(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        contracts_service = self._contracts_service()
        detail = contracts_service.get_contract(auth, contract_id)
        contract = detail.contract
        versions = contracts_service.list_versions(auth, contract_id)
        selected_version = None
        if versions:
            if contract.current_version_number is not None:
                selected_version = next(
                    (v for v in versions if v.version_number == contract.current_version_number),
                    versions[0],
                )
            else:
                selected_version = versions[0]
        deliverables = (
            self._deliverables.list_deliverables(auth, contract_id)
            if self._deliverables is not None
            else []
        )
        warranties = (
            self._warranties.list_warranties(auth, contract_id)
            if self._warranties is not None
            else []
        )
        payment_summary = (
            self._payments.get_overview(auth, contract_id)
            if self._payments is not None
            else None
        )
        pdf_bytes = render_contract_pdf(
            contract=contract,
            parties=detail.parties,
            version=selected_version,
            deliverables=deliverables,
            warranties=warranties,
            payment_summary=payment_summary,
        )
        safe_code = re.sub(r"[^A-Za-z0-9_.-]+", "_", contract.code or contract.id)
        return Response(
            status=200,
            body=pdf_bytes,
            headers={
                "Content-Type": "application/pdf",
                "Content-Disposition": f'attachment; filename="{safe_code}.pdf"',
                **SECURITY_HEADERS,
            },
        )

    def _sign_version(
        self, request: Request, contract_id: str, number: int
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request) if request.body else {}
        self._reject_unknown_fields(data, {"consent_text"})
        signature = self._legal_service().sign_version(
            auth,
            contract_id,
            number,
            consent_text=data.get("consent_text"),
            ip=request.client_ip,
            user_agent=request.header("user-agent"),
        )
        return _json_response(201, {"signature": signature.public_dict()})

    def _list_version_signatures(
        self, request: Request, contract_id: str, number: int
    ) -> Response:
        auth = self._require_auth(request)
        payload = self._legal_service().list_version_signatures(
            auth, contract_id, number
        )
        return _json_response(200, payload)

    def _list_pqrs(self, request: Request) -> Response:
        auth = self._require_auth(request)
        limit = self._int_query(request, "limit", DEFAULT_LIST_LIMIT, 1, MAX_LIST_LIMIT)
        offset = self._int_query(request, "offset", 0, 0, 1_000_000)
        tickets, total = self._legal_service().list_pqrs(
            auth, limit=limit, offset=offset
        )
        return _json_response(
            200,
            {
                "pqrs": [ticket.public_dict() for ticket in tickets],
                "count": len(tickets),
                "total": total,
            },
        )

    def _create_pqrs(self, request: Request) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"category", "subject", "description", "contract_id"}
        )
        ticket = self._legal_service().create_pqrs(
            auth,
            category=data.get("category"),
            subject=data.get("subject"),
            description=data.get("description"),
            contract_id=data.get("contract_id"),
        )
        return _json_response(
            201,
            {"pqrs": ticket.public_dict()},
            {"Location": f"{PQRS_PATH}/{ticket.id}"},
        )

    def _get_pqrs(self, request: Request, ticket_id: str) -> Response:
        auth = self._require_auth(request)
        ticket = self._legal_service().get_pqrs(auth, ticket_id)
        return _json_response(200, {"pqrs": ticket.public_dict()})

    def _patch_pqrs(self, request: Request, ticket_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"status", "response_text"})
        ticket = self._legal_service().respond_pqrs(
            auth,
            ticket_id,
            status=data.get("status"),
            response_text=data.get("response_text"),
        )
        return _json_response(200, {"pqrs": ticket.public_dict()})

    def _verify_audit(self, request: Request) -> Response:
        auth = self._require_auth(request)
        report = self._legal_service().verify_audit_chain(auth)
        return _json_response(200, report)

    # -- garantias, soporte y defectos (modulo 6) ---------------------------

    def _warranties_service(self) -> WarrantyService:
        if self._warranties is None:
            raise NotFoundError("Recurso no encontrado.")
        return self._warranties

    def _create_warranty(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data,
            {
                "contract_version_number",
                "deliverable_id",
                "title",
                "start_date",
                "end_date",
                "support_conditions",
                "support_channels",
                "response_sla_hours",
                "resolution_sla_hours",
            },
        )
        service = self._warranties_service()
        warranty = service.create_warranty(
            auth,
            contract_id,
            contract_version_number=data.get("contract_version_number"),
            deliverable_id=data.get("deliverable_id"),
            title=data.get("title"),
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
            support_conditions=data.get("support_conditions"),
            support_channels=data.get("support_channels"),
            response_sla_hours=data.get("response_sla_hours"),
            resolution_sla_hours=data.get("resolution_sla_hours"),
        )
        return _json_response(
            201,
            {"warranty": service.public(warranty)},
            {"Location": f"{CONTRACTS_PATH}/{contract_id}/warranties/{warranty.id}"},
        )

    def _list_warranties(self, request: Request, contract_id: str) -> Response:
        auth = self._require_auth(request)
        service = self._warranties_service()
        warranties = service.list_warranties(auth, contract_id)
        return _json_response(
            200,
            {
                "warranties": [service.public(item) for item in warranties],
                "count": len(warranties),
            },
        )

    def _get_warranty(
        self, request: Request, contract_id: str, warranty_id: str
    ) -> Response:
        auth = self._require_auth(request)
        service = self._warranties_service()
        warranty = service.get_warranty(auth, contract_id, warranty_id)
        return _json_response(200, {"warranty": service.public(warranty)})

    def _patch_warranty(
        self, request: Request, contract_id: str, warranty_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data,
            {
                "title",
                "start_date",
                "end_date",
                "support_conditions",
                "support_channels",
                "response_sla_hours",
                "resolution_sla_hours",
                "status",
            },
        )
        service = self._warranties_service()
        warranty = service.update_warranty(
            auth,
            contract_id,
            warranty_id,
            title=data["title"] if "title" in data else WARRANTY_UNSET,
            start_date=data["start_date"] if "start_date" in data else WARRANTY_UNSET,
            end_date=data["end_date"] if "end_date" in data else WARRANTY_UNSET,
            support_conditions=(
                data["support_conditions"]
                if "support_conditions" in data
                else WARRANTY_UNSET
            ),
            support_channels=(
                data["support_channels"] if "support_channels" in data else WARRANTY_UNSET
            ),
            response_sla_hours=(
                data["response_sla_hours"]
                if "response_sla_hours" in data
                else WARRANTY_UNSET
            ),
            resolution_sla_hours=(
                data["resolution_sla_hours"]
                if "resolution_sla_hours" in data
                else WARRANTY_UNSET
            ),
            status=data["status"] if "status" in data else WARRANTY_UNSET,
        )
        return _json_response(200, {"warranty": service.public(warranty)})

    def _report_warranty_defect(
        self, request: Request, contract_id: str, warranty_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(
            data, {"title", "description", "severity", "deliverable_id"}
        )
        defect = self._warranties_service().report_defect(
            auth,
            contract_id,
            warranty_id,
            title=data.get("title"),
            description=data.get("description"),
            severity=data.get("severity"),
            deliverable_id=data.get("deliverable_id"),
        )
        return _json_response(
            201,
            {"defect": defect.to_dict()},
            {
                "Location": (
                    f"{CONTRACTS_PATH}/{contract_id}/warranties/{warranty_id}"
                    f"/defects/{defect.id}"
                )
            },
        )

    def _list_warranty_defects(
        self, request: Request, contract_id: str, warranty_id: str
    ) -> Response:
        auth = self._require_auth(request)
        defects = self._warranties_service().list_defects(
            auth, contract_id, warranty_id
        )
        return _json_response(
            200,
            {"defects": [item.to_dict() for item in defects], "count": len(defects)},
        )

    def _add_defect_correction(
        self, request: Request, contract_id: str, warranty_id: str, defect_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"action_type", "summary", "evidence_note"})
        defect, correction = self._warranties_service().add_correction(
            auth,
            contract_id,
            warranty_id,
            defect_id,
            action_type=data.get("action_type"),
            summary=data.get("summary"),
            evidence_note=data.get("evidence_note"),
        )
        return _json_response(
            201,
            {"defect": defect.to_dict(), "correction": correction.to_dict()},
        )

    def _list_defect_corrections(
        self, request: Request, contract_id: str, warranty_id: str, defect_id: str
    ) -> Response:
        auth = self._require_auth(request)
        corrections = self._warranties_service().list_corrections(
            auth, contract_id, warranty_id, defect_id
        )
        return _json_response(
            200,
            {
                "corrections": [item.to_dict() for item in corrections],
                "count": len(corrections),
            },
        )

    def _verify_defect_correction(
        self, request: Request, contract_id: str, warranty_id: str, defect_id: str
    ) -> Response:
        auth = self._require_auth(request)
        self._require_csrf(request, auth)
        data = self._json_body(request)
        self._reject_unknown_fields(data, {"approved", "summary", "evidence_note"})
        defect, correction = self._warranties_service().verify_correction(
            auth,
            contract_id,
            warranty_id,
            defect_id,
            approved=data.get("approved"),
            summary=data.get("summary"),
            evidence_note=data.get("evidence_note"),
        )
        return _json_response(
            200,
            {"defect": defect.to_dict(), "correction": correction.to_dict()},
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

