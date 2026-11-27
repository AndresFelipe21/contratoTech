"""Casos de uso del modulo 4: cumplimiento normativo, evidencia digital y PQRS."""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime
from typing import Callable
from uuid import uuid4

from contrato_tech.application.auth_service import AuthenticatedSession
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.domain.contracts import ContractDenialReason, can_read_contract
from contrato_tech.domain.identity import (
    FORBIDDEN_MESSAGE,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    Role,
    User,
    UserStatus,
    validate_display_name,
)
from contrato_tech.domain.legal import (
    ALREADY_SIGNED_CODE,
    ALREADY_SIGNED_MESSAGE,
    DEFAULT_CONSENT_PURPOSE,
    PRIVACY_POLICY_VERSION,
    ContractSignature,
    LegalAuditAction,
    PqrsStatus,
    PqrsTicket,
    UserConsent,
    compute_document_sha256,
    compute_evidence_hash,
    detect_abusive_clause_warnings,
    format_radicado,
    parse_pqrs_category,
    parse_pqrs_status,
    radicado_sequence,
    validate_consent_text,
    validate_pqrs_description,
    validate_pqrs_response,
    validate_pqrs_subject,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import (
    ContractRepository,
    ContractVersionRepository,
)
from contrato_tech.infrastructure.db import (
    INTEGRITY_ERRORS,
    Database,
    acquire_advisory_lock,
)
from contrato_tech.infrastructure.legal_repositories import (
    ConsentRepository,
    PqrsRepository,
    SignatureRepository,
)
from contrato_tech.infrastructure.repositories import AuditRepository, UserRepository


def _clean_meta(value: object, limit: int) -> str | None:
    if not isinstance(value, str):
        return None
    cleaned = value.strip()
    return cleaned[:limit] if cleaned else None


class LegalService:
    def __init__(
        self,
        *,
        db: Database,
        users: UserRepository,
        contracts: ContractRepository,
        versions: ContractVersionRepository,
        consents: ConsentRepository,
        signatures: SignatureRepository,
        pqrs: PqrsRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._users = users
        self._contracts = contracts
        self._versions = versions
        self._consents = consents
        self._signatures = signatures
        self._pqrs = pqrs
        self._audit = audit
        self._authorization = authorization
        self._now = now

    # -- Habeas Data y consentimiento (Ley 1581/2012, Const. Art. 15) -------

    def record_privacy_consent(
        self,
        *,
        user_id: str,
        policy_version: str = PRIVACY_POLICY_VERSION,
        purpose: str = DEFAULT_CONSENT_PURPOSE,
        ip: object = None,
        user_agent: object = None,
    ) -> UserConsent:
        now = self._now()
        consent = UserConsent(
            id=uuid4().hex,
            user_id=user_id,
            policy_version=policy_version,
            purpose=purpose,
            accepted_at=now,
            ip=_clean_meta(ip, 45),
            user_agent=_clean_meta(user_agent, 300),
        )
        with self._db.transaction() as connection:
            self._consents.add(connection, consent)
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.PRIVACY_CONSENT_RECORDED.value,
                result="success",
                actor_user_id=user_id,
                object_type="user_consent",
                object_id=consent.id,
                metadata={"policy_version": policy_version},
            )
        return consent

    def update_own_profile(
        self, auth: AuthenticatedSession, *, display_name: object
    ) -> User:
        """Derecho de actualizacion y rectificacion del titular (Const. Art. 15, Ley 1581)."""
        clean_name = validate_display_name(display_name)
        now = self._now()
        with self._db.transaction() as connection:
            self._users.update_display_name(
                connection, auth.user.id, display_name=clean_name, updated_at=now
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.PROFILE_RECTIFIED.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="user",
                object_id=auth.user.id,
                metadata={"previous_name": auth.user.display_name, "new_name": clean_name},
            )
        return replace(auth.user, display_name=clean_name, updated_at=now)

    def export_personal_data(self, auth: AuthenticatedSession) -> dict[str, object]:
        """Derecho de acceso/consulta del titular (Const. Art. 15, Ley 1581 Art. 8)."""
        now = self._now()
        with self._db.transaction() as connection:
            consents = self._consents.list_for_user(connection, auth.user.id)
            contracts = self._contracts.list_accessible(
                connection,
                user_id=auth.user.id,
                include_all=(auth.user.role is Role.ADMIN),
                limit=200,
                offset=0,
            )
            tickets = self._pqrs.list_tickets(
                connection, user_id=auth.user.id, include_all=False, limit=200, offset=0
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.PERSONAL_DATA_EXPORTED.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="user",
                object_id=auth.user.id,
                metadata={"consents": len(consents), "pqrs": len(tickets)},
            )
        return {
            "exported_at": now.isoformat(),
            "user": auth.user.public_dict(),
            "consents": [item.public_dict() for item in consents],
            "contracts": [
                {"id": c.id, "code": c.code, "title": c.title, "status": c.status.value}
                for c in contracts
            ],
            "pqrs": [t.public_dict() for t in tickets],
        }

    # -- Firma electronica y evidencia digital (Ley 527/1999, Dec. 2364) ----

    def sign_version(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        version_number: int,
        *,
        consent_text: object = None,
        ip: object = None,
        user_agent: object = None,
    ) -> ContractSignature:
        if auth.user.status is not UserStatus.ACTIVE:
            raise ForbiddenError(FORBIDDEN_MESSAGE)

        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato no existe.")
            member_role = self._contracts.member_role(
                connection, contract_id, auth.user.id
            )
            is_member = member_role is not None
            if not can_read_contract(auth.user, is_member=is_member):
                self._authorization.record_denial(
                    actor_user_id=auth.user.id,
                    reason=ContractDenialReason.NOT_MEMBER.value,
                    object_type="contract",
                    object_id=contract_id,
                    metadata={"permission": "contracts:sign"},
                )
                raise ForbiddenError(FORBIDDEN_MESSAGE)
            if not is_member and auth.user.role is not Role.ADMIN:
                raise ForbiddenError(FORBIDDEN_MESSAGE)
            version = self._versions.get(connection, contract_id, version_number)
            if version is None:
                raise NotFoundError("La version indicada no existe.")

        now = self._now()
        clean_consent = validate_consent_text(
            consent_text, version_number=version_number
        )
        doc_hash = compute_document_sha256(
            title=version.title,
            scope_summary=version.scope_summary,
            content=version.content,
        )
        signed_at_iso = now.isoformat()
        ev_hash = compute_evidence_hash(
            contract_id=contract_id,
            version_number=version_number,
            user_id=auth.user.id,
            document_hash=doc_hash,
            consent_text=clean_consent,
            signed_at=signed_at_iso,
        )
        signer_role = member_role.value if member_role else auth.user.role.value
        signature = ContractSignature(
            id=uuid4().hex,
            contract_id=contract_id,
            version_number=version_number,
            user_id=auth.user.id,
            signer_role=signer_role,
            signer_name=auth.user.display_name,
            signer_email=auth.user.email,
            signature_method="electronic_click_with_evidence",
            document_hash=doc_hash,
            consent_text=clean_consent,
            evidence_hash=ev_hash,
            ip=_clean_meta(ip, 45),
            user_agent=_clean_meta(user_agent, 300),
            signed_at=now,
        )
        try:
            with self._db.transaction() as connection:
                self._signatures.add(connection, signature)
                self._audit.append(
                    connection,
                    occurred_at=now,
                    action=LegalAuditAction.VERSION_SIGNED.value,
                    result="success",
                    actor_user_id=auth.user.id,
                    object_type="contract",
                    object_id=contract_id,
                    metadata={
                        "version": version_number,
                        "document_hash": doc_hash,
                        "evidence_hash": ev_hash,
                    },
                )
        except INTEGRITY_ERRORS:
            raise ConflictError(
                ALREADY_SIGNED_MESSAGE, code=ALREADY_SIGNED_CODE
            ) from None

        return signature

    def list_version_signatures(
        self, auth: AuthenticatedSession, contract_id: str, version_number: int
    ) -> dict[str, object]:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato no existe.")
            is_member = self._contracts.is_member(connection, contract_id, auth.user.id)
            if not can_read_contract(auth.user, is_member=is_member):
                self._authorization.record_denial(
                    actor_user_id=auth.user.id,
                    reason=ContractDenialReason.NOT_MEMBER.value,
                    object_type="contract",
                    object_id=contract_id,
                    metadata={"permission": "contracts:read"},
                )
                raise ForbiddenError(FORBIDDEN_MESSAGE)
            version = self._versions.get(connection, contract_id, version_number)
            if version is None:
                raise NotFoundError("La version indicada no existe.")
            signatures = self._signatures.list_for_version(
                connection, contract_id, version_number
            )
        doc_hash = compute_document_sha256(
            title=version.title,
            scope_summary=version.scope_summary,
            content=version.content,
        )
        return {
            "contract_id": contract_id,
            "version_number": version_number,
            "document_hash": doc_hash,
            "signatures": [item.public_dict() for item in signatures],
            "count": len(signatures),
        }

    # -- Revision de clausulas y cumplimiento (Ley 1480 Arts. 42-43) --------

    def check_contract_compliance(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> dict[str, object]:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato no existe.")
            is_member = self._contracts.is_member(connection, contract_id, auth.user.id)
            if not can_read_contract(auth.user, is_member=is_member):
                raise ForbiddenError(FORBIDDEN_MESSAGE)
            versions = self._versions.list_for_contract(connection, contract_id)
        if not versions:
            raise NotFoundError("El contrato no tiene versiones.")
        target = next(
            (v for v in versions if v.version_number == contract.current_version_number),
            versions[-1],
        )
        warnings = detect_abusive_clause_warnings(target.content)
        doc_hash = compute_document_sha256(
            title=target.title,
            scope_summary=target.scope_summary,
            content=target.content,
        )
        return {
            "contract_id": contract.id,
            "version_number": target.version_number,
            "document_hash": doc_hash,
            "warnings": warnings,
            "warning_count": len(warnings),
        }

    # -- Canal PQRS (Ley 1480 Arts. 49-50, Ley 2439/2024 Art. 4) ------------

    def create_pqrs(
        self,
        auth: AuthenticatedSession,
        *,
        category: object,
        subject: object,
        description: object,
        contract_id: object = None,
    ) -> PqrsTicket:
        if auth.user.status is not UserStatus.ACTIVE:
            raise ForbiddenError(FORBIDDEN_MESSAGE)
        valid_category = parse_pqrs_category(category)
        valid_subject = validate_pqrs_subject(subject)
        valid_description = validate_pqrs_description(description)
        clean_contract_id = (
            contract_id.strip()
            if isinstance(contract_id, str) and contract_id.strip()
            else None
        )
        now = self._now()

        with self._db.transaction() as connection:
            if clean_contract_id is not None:
                contract = self._contracts.get(connection, clean_contract_id)
                if contract is None:
                    raise NotFoundError("El contrato indicado no existe.")
                is_member = self._contracts.is_member(
                    connection, clean_contract_id, auth.user.id
                )
                if not can_read_contract(auth.user, is_member=is_member):
                    raise ForbiddenError(FORBIDDEN_MESSAGE)

            acquire_advisory_lock(connection, f"pqrs_radicado:{now.year}")
            existing = self._pqrs.list_radicados_for_year(connection, now.year)
            next_seq = max((radicado_sequence(code) for code in existing), default=0) + 1
            ticket = PqrsTicket(
                id=uuid4().hex,
                radicado=format_radicado(now.year, next_seq),
                user_id=auth.user.id,
                contract_id=clean_contract_id,
                category=valid_category,
                subject=valid_subject,
                description=valid_description,
                status=PqrsStatus.RADICADA,
                response_text=None,
                responded_by=None,
                responded_at=None,
                created_at=now,
                updated_at=now,
            )
            self._pqrs.add(connection, ticket)
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.PQRS_CREATED.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="pqrs",
                object_id=ticket.id,
                metadata={"radicado": ticket.radicado, "category": ticket.category.value},
            )
        return ticket

    def list_pqrs(
        self, auth: AuthenticatedSession, *, limit: int = 100, offset: int = 0
    ) -> tuple[list[PqrsTicket], int]:
        include_all = auth.user.role is Role.ADMIN
        with self._db.connect() as connection:
            items = self._pqrs.list_tickets(
                connection,
                user_id=auth.user.id,
                include_all=include_all,
                limit=limit,
                offset=offset,
            )
            total = self._pqrs.count_tickets(
                connection, user_id=auth.user.id, include_all=include_all
            )
        return items, total

    def get_pqrs(self, auth: AuthenticatedSession, ticket_id: str) -> PqrsTicket:
        with self._db.connect() as connection:
            ticket = self._pqrs.get_by_id(connection, ticket_id)
        if ticket is None:
            raise NotFoundError("La PQRS indicada no existe.")
        if auth.user.role is not Role.ADMIN and ticket.user_id != auth.user.id:
            raise ForbiddenError(FORBIDDEN_MESSAGE)
        return ticket

    def respond_pqrs(
        self,
        auth: AuthenticatedSession,
        ticket_id: str,
        *,
        status: object,
        response_text: object = None,
    ) -> PqrsTicket:
        if auth.user.role is not Role.ADMIN or auth.user.status is not UserStatus.ACTIVE:
            raise ForbiddenError(FORBIDDEN_MESSAGE)
        new_status = parse_pqrs_status(status)
        clean_response = (
            validate_pqrs_response(response_text)
            if response_text is not None
            else None
        )
        if new_status is PqrsStatus.RESUELTA and not clean_response:
            raise ConflictError(
                "Debe registrar una respuesta para marcar la PQRS como resuelta."
            )
        now = self._now()
        with self._db.transaction() as connection:
            ticket = self._pqrs.get_by_id(connection, ticket_id)
            if ticket is None:
                raise NotFoundError("La PQRS indicada no existe.")
            final_response = clean_response if clean_response is not None else ticket.response_text
            self._pqrs.update_response(
                connection,
                ticket_id,
                status=new_status,
                response_text=final_response,
                responded_by=auth.user.id,
                responded_at=now,
                updated_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.PQRS_UPDATED.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="pqrs",
                object_id=ticket_id,
                metadata={"status": new_status.value, "radicado": ticket.radicado},
            )
            updated = self._pqrs.get_by_id(connection, ticket_id)
        assert updated is not None
        return updated

    # -- Verificacion de integridad de bitacora (Ley 527 / Ley 1581 / Ley 1273)

    def verify_audit_chain(self, auth: AuthenticatedSession) -> dict[str, object]:
        if auth.user.status is not UserStatus.ACTIVE or auth.user.role not in {
            Role.ADMIN,
            Role.REVIEWER,
        }:
            raise ForbiddenError(FORBIDDEN_MESSAGE)
        now = self._now()
        with self._db.transaction() as connection:
            valid = self._audit.verify_chain(connection)
            entries = self._audit.entries(connection)
            self._audit.append(
                connection,
                occurred_at=now,
                action=LegalAuditAction.AUDIT_CHAIN_VERIFIED.value,
                result="success" if valid else "failure",
                actor_user_id=auth.user.id,
                object_type="audit_log",
                object_id="chain",
                metadata={"valid": valid, "entries_checked": len(entries)},
            )
        return {
            "valid": valid,
            "entries_checked": len(entries),
            "verified_at": now.isoformat(),
        }
