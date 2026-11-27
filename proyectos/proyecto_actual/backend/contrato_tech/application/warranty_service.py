"""Casos de uso del modulo 6: garantias, soporte, defectos y correcciones.

- Periodos de garantia y condiciones de soporte ligados al contrato (y
  opcionalmente a un entregable).
- Seguimiento a defectos posteriores a la entrega con numeracion consecutiva.
- Historial append-only de diagnosticos, correcciones y verificaciones.
- Separacion de funciones: la verificacion de la correccion la realiza AC-02
  miembro y nunca el autor de la correccion.
- Toda escritura y denegacion se audita.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime
from typing import Callable
from uuid import uuid4

from contrato_tech.application.auth_service import AuthenticatedSession
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.domain.contracts import (
    CLOSED_CONTRACT_CODE,
    CLOSED_CONTRACT_MESSAGE,
    Contract,
    ContractDenialReason,
    can_read_contract,
)
from contrato_tech.domain.identity import (
    FORBIDDEN_MESSAGE,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    Role,
    ValidationError,
)
from contrato_tech.domain.warranties import (
    DEFECT_CLOSED_CODE,
    DEFECT_CLOSED_MESSAGE,
    DEFECT_NOT_AWAITING_VERIFICATION_CODE,
    DEFECT_NOT_AWAITING_VERIFICATION_MESSAGE,
    WARRANTY_CLOSED_CODE,
    WARRANTY_CLOSED_MESSAGE,
    WARRANTY_EXPIRED_CODE,
    WARRANTY_EXPIRED_MESSAGE,
    WARRANTY_SUSPENDED_CODE,
    WARRANTY_SUSPENDED_MESSAGE,
    CorrectionActionType,
    DefectStatus,
    Warranty,
    WarrantyAuditAction,
    WarrantyCorrection,
    WarrantyDefect,
    WarrantyStatus,
    can_manage_warranty,
    can_report_defect,
    can_submit_correction,
    can_verify_correction,
    next_status_for_correction,
    parse_correction_action,
    parse_severity,
    parse_warranty_status,
    validate_date,
    validate_date_range,
    validate_defect_description,
    validate_optional_evidence_note,
    validate_sla_hours,
    validate_summary,
    validate_support_channels,
    validate_support_conditions,
    validate_title,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import (
    ContractRepository,
    ContractVersionRepository,
)
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.deliverable_repositories import DeliverableRepository
from contrato_tech.infrastructure.repositories import AuditRepository
from contrato_tech.infrastructure.warranty_repositories import (
    CorrectionRepository,
    DefectRepository,
    WarrantyRepository,
)

UNSET: object = object()

_MANAGE_ROLES = frozenset({Role.ADMIN, Role.CLIENT, Role.DEVELOPER})
_CORRECTION_ROLES = frozenset({Role.ADMIN, Role.DEVELOPER})


class WarrantyService:
    def __init__(
        self,
        *,
        db: Database,
        contracts: ContractRepository,
        versions: ContractVersionRepository,
        deliverables: DeliverableRepository,
        warranties: WarrantyRepository,
        defects: DefectRepository,
        corrections: CorrectionRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._contracts = contracts
        self._versions = versions
        self._deliverables = deliverables
        self._warranties = warranties
        self._defects = defects
        self._corrections = corrections
        self._audit = audit
        self._authorization = authorization
        self._now = now

    def public(self, warranty: Warranty) -> dict[str, object]:
        return warranty.to_dict(as_of=self._now().date())

    # -- garantias y soporte ------------------------------------------------

    def create_warranty(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        contract_version_number: object,
        deliverable_id: object = None,
        title: object,
        start_date: object,
        end_date: object,
        support_conditions: object,
        support_channels: object,
        response_sla_hours: object,
        resolution_sla_hours: object = None,
    ) -> Warranty:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_warranty(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._denial_reason(
                    auth, is_member=is_member, allowed=_MANAGE_ROLES
                ),
                object_type="contract",
                object_id=contract.id,
            )
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)

        version_number = self._parse_version_number(contract_version_number)
        clean_deliverable_id = self._validate_optional_deliverable(
            contract.id, deliverable_id
        )
        clean_title = validate_title(title, label="El titulo de la garantia")
        clean_start, clean_end = validate_date_range(start_date, end_date)
        clean_conditions = validate_support_conditions(support_conditions)
        clean_channels = validate_support_channels(support_channels)
        clean_response_sla = validate_sla_hours(
            response_sla_hours, field_name="El SLA de respuesta", required=True
        )
        assert clean_response_sla is not None
        clean_resolution_sla = validate_sla_hours(
            resolution_sla_hours, field_name="El SLA de resolucion", required=False
        )
        if (
            clean_resolution_sla is not None
            and clean_resolution_sla < clean_response_sla
        ):
            raise ValidationError(
                "El SLA de resolucion no puede ser menor que el SLA de respuesta."
            )

        with self._db.transaction() as connection:
            if self._versions.get(connection, contract.id, version_number) is None:
                raise ValidationError(
                    "La version de contrato indicada no existe en el expediente."
                )
            now = self._now()
            warranty = Warranty(
                id=str(uuid4()),
                contract_id=contract.id,
                contract_version_number=version_number,
                deliverable_id=clean_deliverable_id,
                title=clean_title,
                start_date=clean_start,
                end_date=clean_end,
                support_conditions=clean_conditions,
                support_channels=clean_channels,
                response_sla_hours=clean_response_sla,
                resolution_sla_hours=clean_resolution_sla,
                status=WarrantyStatus.ACTIVE,
                created_by=auth.user.id,
                created_at=now,
                updated_at=now,
            )
            self._warranties.add(connection, warranty)
            self._audit.append(
                connection,
                occurred_at=now,
                action=WarrantyAuditAction.WARRANTY_CREATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="warranty",
                object_id=warranty.id,
                metadata={
                    "contract_id": contract.id,
                    "start_date": warranty.start_date.isoformat(),
                    "end_date": warranty.end_date.isoformat(),
                },
            )
            return warranty

    def list_warranties(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> list[Warranty]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_read_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=ContractDenialReason.NOT_MEMBER.value,
                object_type="contract",
                object_id=contract.id,
            )
        with self._db.connect() as connection:
            return self._warranties.list_for_contract(connection, contract.id)

    def get_warranty(
        self, auth: AuthenticatedSession, contract_id: str, warranty_id: str
    ) -> Warranty:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_read_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=ContractDenialReason.NOT_MEMBER.value,
                object_type="warranty",
                object_id=warranty_id,
            )
        with self._db.connect() as connection:
            return self._require_warranty(connection, contract.id, warranty_id)

    def update_warranty(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        warranty_id: str,
        *,
        title: object = UNSET,
        start_date: object = UNSET,
        end_date: object = UNSET,
        support_conditions: object = UNSET,
        support_channels: object = UNSET,
        response_sla_hours: object = UNSET,
        resolution_sla_hours: object = UNSET,
        status: object = UNSET,
    ) -> Warranty:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_manage_warranty(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._denial_reason(
                    auth, is_member=is_member, allowed=_MANAGE_ROLES
                ),
                object_type="warranty",
                object_id=warranty_id,
            )
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)

        with self._db.transaction() as connection:
            current = self._require_warranty(connection, contract.id, warranty_id)
            if current.status is WarrantyStatus.CLOSED:
                raise ConflictError(WARRANTY_CLOSED_MESSAGE, code=WARRANTY_CLOSED_CODE)

            new_title = (
                validate_title(title, label="El titulo de la garantia")
                if title is not UNSET
                else current.title
            )
            new_start = (
                validate_date(start_date, field_name="La fecha de inicio")
                if start_date is not UNSET
                else current.start_date
            )
            new_end = (
                validate_date(end_date, field_name="La fecha de fin")
                if end_date is not UNSET
                else current.end_date
            )
            if new_end < new_start:
                raise ValidationError(
                    "La fecha de fin de garantia no puede ser anterior a la fecha de inicio."
                )
            new_conditions = (
                validate_support_conditions(support_conditions)
                if support_conditions is not UNSET
                else current.support_conditions
            )
            new_channels = (
                validate_support_channels(support_channels)
                if support_channels is not UNSET
                else current.support_channels
            )
            new_response_sla = (
                validate_sla_hours(
                    response_sla_hours, field_name="El SLA de respuesta", required=True
                )
                if response_sla_hours is not UNSET
                else current.response_sla_hours
            )
            assert new_response_sla is not None
            new_resolution_sla = (
                validate_sla_hours(
                    resolution_sla_hours,
                    field_name="El SLA de resolucion",
                    required=False,
                )
                if resolution_sla_hours is not UNSET
                else current.resolution_sla_hours
            )
            if (
                new_resolution_sla is not None
                and new_resolution_sla < new_response_sla
            ):
                raise ValidationError(
                    "El SLA de resolucion no puede ser menor que el SLA de respuesta."
                )
            new_status = (
                parse_warranty_status(status)
                if status is not UNSET
                else current.status
            )

            now = self._now()
            updated = replace(
                current,
                title=new_title,
                start_date=new_start,
                end_date=new_end,
                support_conditions=new_conditions,
                support_channels=new_channels,
                response_sla_hours=new_response_sla,
                resolution_sla_hours=new_resolution_sla,
                status=new_status,
                updated_at=now,
            )
            self._warranties.update(connection, updated)
            self._audit.append(
                connection,
                occurred_at=now,
                action=WarrantyAuditAction.WARRANTY_UPDATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="warranty",
                object_id=updated.id,
                metadata={"status": updated.status.value},
            )
            return updated

    # -- defectos post-entrega ----------------------------------------------

    def report_defect(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        warranty_id: str,
        *,
        title: object,
        description: object,
        severity: object,
        deliverable_id: object = None,
    ) -> WarrantyDefect:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_report_defect(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._denial_reason(
                    auth, is_member=is_member, allowed=_MANAGE_ROLES
                ),
                object_type="warranty",
                object_id=warranty_id,
            )
        clean_title = validate_title(title, label="El titulo del defecto")
        clean_description = validate_defect_description(description)
        clean_severity = parse_severity(severity)
        clean_deliverable_id = self._validate_optional_deliverable(
            contract.id, deliverable_id
        )

        with self._db.transaction() as connection:
            warranty = self._require_warranty(connection, contract.id, warranty_id)
            if warranty.status is WarrantyStatus.CLOSED:
                raise ConflictError(WARRANTY_CLOSED_MESSAGE, code=WARRANTY_CLOSED_CODE)
            if warranty.status is WarrantyStatus.SUSPENDED:
                raise ConflictError(
                    WARRANTY_SUSPENDED_MESSAGE, code=WARRANTY_SUSPENDED_CODE
                )
            now = self._now()
            if warranty.is_expired(as_of=now.date()):
                raise ConflictError(WARRANTY_EXPIRED_MESSAGE, code=WARRANTY_EXPIRED_CODE)

            target_deliverable = clean_deliverable_id or warranty.deliverable_id
            defect_number = self._defects.next_number(connection, warranty.id)
            defect = WarrantyDefect(
                id=str(uuid4()),
                warranty_id=warranty.id,
                contract_id=contract.id,
                deliverable_id=target_deliverable,
                defect_number=defect_number,
                title=clean_title,
                description=clean_description,
                severity=clean_severity,
                status=DefectStatus.OPEN,
                reported_by=auth.user.id,
                reported_at=now,
                updated_at=now,
            )
            self._defects.add(connection, defect)
            self._audit.append(
                connection,
                occurred_at=now,
                action=WarrantyAuditAction.DEFECT_REPORT.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="warranty_defect",
                object_id=defect.id,
                metadata={
                    "warranty_id": warranty.id,
                    "defect_number": defect.defect_number,
                    "severity": defect.severity.value,
                },
            )
            return defect

    def list_defects(
        self, auth: AuthenticatedSession, contract_id: str, warranty_id: str
    ) -> list[WarrantyDefect]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_read_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=ContractDenialReason.NOT_MEMBER.value,
                object_type="warranty",
                object_id=warranty_id,
            )
        with self._db.connect() as connection:
            self._require_warranty(connection, contract.id, warranty_id)
            return self._defects.list_for_warranty(connection, contract.id, warranty_id)

    # -- correcciones y verificacion ----------------------------------------

    def add_correction(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        warranty_id: str,
        defect_id: str,
        *,
        action_type: object,
        summary: object,
        evidence_note: object = None,
    ) -> tuple[WarrantyDefect, WarrantyCorrection]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_submit_correction(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._denial_reason(
                    auth, is_member=is_member, allowed=_CORRECTION_ROLES
                ),
                object_type="warranty_defect",
                object_id=defect_id,
            )
        clean_action = parse_correction_action(action_type)
        clean_summary = validate_summary(summary)
        clean_evidence = validate_optional_evidence_note(evidence_note)

        with self._db.transaction() as connection:
            self._require_warranty(connection, contract.id, warranty_id)
            defect = self._require_defect(connection, contract.id, warranty_id, defect_id)
            if defect.status in {DefectStatus.VERIFIED, DefectStatus.CLOSED}:
                raise ConflictError(DEFECT_CLOSED_MESSAGE, code=DEFECT_CLOSED_CODE)

            next_status = next_status_for_correction(defect.status, clean_action)
            now = self._now()
            correction = WarrantyCorrection(
                id=str(uuid4()),
                defect_id=defect.id,
                correction_number=self._corrections.next_number(connection, defect.id),
                action_type=clean_action,
                summary=clean_summary,
                evidence_note=clean_evidence,
                created_by=auth.user.id,
                created_at=now,
            )
            self._corrections.add(connection, correction)
            self._defects.update_status(
                connection, defect_id=defect.id, status=next_status, updated_at=now
            )
            updated_defect = replace(defect, status=next_status, updated_at=now)
            self._audit.append(
                connection,
                occurred_at=now,
                action=WarrantyAuditAction.CORRECTION_ADD.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="warranty_correction",
                object_id=correction.id,
                metadata={
                    "defect_id": defect.id,
                    "action_type": clean_action.value,
                    "new_status": next_status.value,
                },
            )
            return updated_defect, correction

    def list_corrections(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        warranty_id: str,
        defect_id: str,
    ) -> list[WarrantyCorrection]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_read_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=ContractDenialReason.NOT_MEMBER.value,
                object_type="warranty_defect",
                object_id=defect_id,
            )
        with self._db.connect() as connection:
            self._require_warranty(connection, contract.id, warranty_id)
            self._require_defect(connection, contract.id, warranty_id, defect_id)
            return self._corrections.list_for_defect(connection, defect_id)

    def verify_correction(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        warranty_id: str,
        defect_id: str,
        *,
        approved: object,
        summary: object,
        evidence_note: object = None,
    ) -> tuple[WarrantyDefect, WarrantyCorrection]:
        contract, is_member = self._load_contract(auth, contract_id)
        if not isinstance(approved, bool):
            raise ValidationError("El campo approved debe ser booleano (true o false).")
        clean_summary = validate_summary(summary)
        clean_evidence = validate_optional_evidence_note(evidence_note)

        with self._db.connect() as connection:
            self._require_warranty(connection, contract.id, warranty_id)
            defect = self._require_defect(connection, contract.id, warranty_id, defect_id)
            if defect.status is not DefectStatus.FIX_SUBMITTED:
                raise ConflictError(
                    DEFECT_NOT_AWAITING_VERIFICATION_MESSAGE,
                    code=DEFECT_NOT_AWAITING_VERIFICATION_CODE,
                )
            latest_fix = self._corrections.latest_fix_submission(connection, defect.id)

        is_author = latest_fix is not None and latest_fix.created_by == auth.user.id
        if not can_verify_correction(
            auth.user, is_member=is_member, is_correction_author=is_author
        ):
            if not is_member:
                reason = ContractDenialReason.NOT_MEMBER.value
            elif is_author:
                reason = "self_verification"
            else:
                reason = ContractDenialReason.ROLE_NOT_ALLOWED.value
            self._deny(
                auth,
                reason=reason,
                object_type="warranty_defect",
                object_id=defect.id,
            )

        with self._db.transaction() as connection:
            defect = self._require_defect(connection, contract.id, warranty_id, defect_id)
            if defect.status is not DefectStatus.FIX_SUBMITTED:
                raise ConflictError(
                    DEFECT_NOT_AWAITING_VERIFICATION_MESSAGE,
                    code=DEFECT_NOT_AWAITING_VERIFICATION_CODE,
                )

            action = (
                CorrectionActionType.VERIFICATION_ACCEPTED
                if approved
                else CorrectionActionType.VERIFICATION_REJECTED
            )
            next_status = DefectStatus.VERIFIED if approved else DefectStatus.IN_PROGRESS
            now = self._now()
            correction = WarrantyCorrection(
                id=str(uuid4()),
                defect_id=defect.id,
                correction_number=self._corrections.next_number(connection, defect.id),
                action_type=action,
                summary=clean_summary,
                evidence_note=clean_evidence,
                created_by=auth.user.id,
                created_at=now,
            )
            self._corrections.add(connection, correction)
            self._defects.update_status(
                connection, defect_id=defect.id, status=next_status, updated_at=now
            )
            updated_defect = replace(defect, status=next_status, updated_at=now)
            self._audit.append(
                connection,
                occurred_at=now,
                action=WarrantyAuditAction.CORRECTION_VERIFY.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="warranty_correction",
                object_id=correction.id,
                metadata={
                    "defect_id": defect.id,
                    "approved": approved,
                    "new_status": next_status.value,
                },
            )
            return updated_defect, correction

    # -- utilidades internas ------------------------------------------------

    def _load_contract(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> tuple[Contract, bool]:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("Contrato no encontrado.")
            is_member = self._contracts.is_member(
                connection, contract.id, auth.user.id
            )
        return contract, is_member

    def _require_warranty(
        self, connection, contract_id: str, warranty_id: str
    ) -> Warranty:
        warranty = self._warranties.get(connection, contract_id, warranty_id)
        if warranty is None:
            raise NotFoundError("Garantia no encontrada en el contrato.")
        return warranty

    def _require_defect(
        self, connection, contract_id: str, warranty_id: str, defect_id: str
    ) -> WarrantyDefect:
        defect = self._defects.get(connection, contract_id, warranty_id, defect_id)
        if defect is None:
            raise NotFoundError("Defecto no encontrado en la garantia.")
        return defect

    def _validate_optional_deliverable(
        self, contract_id: str, raw: object
    ) -> str | None:
        if raw is None or (isinstance(raw, str) and not raw.strip()):
            return None
        if not isinstance(raw, str):
            raise ValidationError("El entregable asociado debe ser un identificador valido.")
        deliverable_id = raw.strip()
        with self._db.connect() as connection:
            found = self._deliverables.get(connection, contract_id, deliverable_id)
        if found is None:
            raise ValidationError("El entregable indicado no pertenece al contrato.")
        return found.id

    def _parse_version_number(self, raw: object) -> int:
        if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
            raise ValidationError("contract_version_number debe ser un entero positivo.")
        return raw

    def _denial_reason(
        self,
        auth: AuthenticatedSession,
        *,
        is_member: bool,
        allowed: frozenset[Role],
    ) -> str:
        if auth.user.role not in allowed:
            return ContractDenialReason.ROLE_NOT_ALLOWED.value
        if not is_member:
            return ContractDenialReason.NOT_MEMBER.value
        return ContractDenialReason.ROLE_NOT_ALLOWED.value

    def _deny(
        self,
        auth: AuthenticatedSession,
        *,
        reason: str,
        object_type: str,
        object_id: str,
    ) -> None:
        self._authorization.record_denial(
            actor_user_id=auth.user.id,
            reason=reason,
            object_type=object_type,
            object_id=object_id,
        )
        raise ForbiddenError(FORBIDDEN_MESSAGE)
