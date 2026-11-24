"""Casos de uso del modulo 3: alcance, entregables y aceptacion.

- Entregables con criterios verificables ligados a una version del contrato.
- Envios inmutables; la decision (aceptacion o rechazo) la toma AC-02 y nunca
  el autor del envio (DP-04).
- El rechazo exige observaciones; un rechazo permite reenviar.
- El vencimiento del plazo no acepta por silencio: el entregable sigue
  `submitted` y se marca `overdue` (DP-07).
- Toda escritura y denegacion se audita.
Trazabilidad: F-05, F-06, F-07, RF-06, RF-07, RF-13, RF-14, RN-03, RN-05,
RN-06, DP-04, DP-07.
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
from contrato_tech.domain.deliverables import (
    AWAITING_DECISION_CODE,
    AWAITING_DECISION_MESSAGE,
    DELIVERABLE_ACCEPTED_CODE,
    DELIVERABLE_ACCEPTED_MESSAGE,
    DELIVERABLE_NOT_PENDING_CODE,
    DELIVERABLE_NOT_PENDING_MESSAGE,
    SUBMISSION_DECIDED_CODE,
    SUBMISSION_DECIDED_MESSAGE,
    Decision,
    Deliverable,
    DeliverableAuditAction,
    DeliverableDecision,
    DeliverableStatus,
    Submission,
    SubmissionStatus,
    can_create_deliverable,
    can_decide_deliverable,
    can_submit_deliverable,
    can_update_deliverable,
    decision_audit_action,
    parse_decision,
    status_for_decision,
    submission_status_for_decision,
    validate_criteria,
    validate_description,
    validate_due_date,
    validate_evidence_note,
    validate_observations,
    validate_title,
)
from contrato_tech.domain.identity import (
    FORBIDDEN_MESSAGE,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    Role,
    ValidationError,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import (
    ContractRepository,
    ContractVersionRepository,
)
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.deliverable_repositories import (
    DecisionRepository,
    DeliverableRepository,
    SubmissionRepository,
)
from contrato_tech.infrastructure.repositories import AuditRepository

UNSET: object = object()

_DELIVERABLE_ROLES = frozenset({Role.ADMIN, Role.CLIENT, Role.DEVELOPER})
_SUBMIT_ROLES = frozenset({Role.ADMIN, Role.DEVELOPER})


class DeliverableService:
    def __init__(
        self,
        *,
        db: Database,
        contracts: ContractRepository,
        versions: ContractVersionRepository,
        deliverables: DeliverableRepository,
        submissions: SubmissionRepository,
        decisions: DecisionRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._contracts = contracts
        self._versions = versions
        self._deliverables = deliverables
        self._submissions = submissions
        self._decisions = decisions
        self._audit = audit
        self._authorization = authorization
        self._now = now

    # -- alta ---------------------------------------------------------------

    def create_deliverable(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        contract_version_number: object,
        title: object,
        description: object,
        acceptance_criteria: object,
        due_date: object = None,
    ) -> Deliverable:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_create_deliverable(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _DELIVERABLE_ROLES),
                permission="deliverables:create",
                contract_id=contract.id,
            )
        self._ensure_open(contract)

        version_number = self._validate_version_number(contract_version_number)
        valid_title = validate_title(title)
        valid_description = validate_description(description)
        valid_criteria = validate_criteria(acceptance_criteria)
        valid_due_date = validate_due_date(due_date)

        with self._db.connect() as connection:
            version = self._versions.get(connection, contract.id, version_number)
        if version is None:
            raise ValidationError("La version del contrato indicada no existe.")

        now = self._now()
        deliverable = Deliverable(
            id=uuid4().hex,
            contract_id=contract.id,
            contract_version_number=version_number,
            title=valid_title,
            description=valid_description,
            acceptance_criteria=valid_criteria,
            due_date=valid_due_date,
            status=DeliverableStatus.PENDING,
            created_by=auth.user.id,
            created_at=now,
            updated_at=now,
        )
        with self._db.transaction() as connection:
            self._deliverables.add(connection, deliverable)
            self._audit.append(
                connection,
                occurred_at=now,
                action=DeliverableAuditAction.DELIVERABLE_CREATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="deliverable",
                object_id=deliverable.id,
                metadata={
                    "contract_id": contract.id,
                    "contract_version": version_number,
                    "criteria": len(valid_criteria),
                },
            )
        return deliverable

    # -- consulta -----------------------------------------------------------

    def list_deliverables(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> list[Deliverable]:
        contract, is_member = self._load_contract(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        with self._db.connect() as connection:
            return self._deliverables.list_for_contract(connection, contract.id)

    def get_deliverable(
        self, auth: AuthenticatedSession, contract_id: str, deliverable_id: str
    ) -> Deliverable:
        contract, is_member = self._load_contract(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        return self._load_deliverable(contract.id, deliverable_id)

    def list_submissions(
        self, auth: AuthenticatedSession, contract_id: str, deliverable_id: str
    ) -> list[tuple[Submission, DeliverableDecision | None]]:
        contract, is_member = self._load_contract(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        deliverable = self._load_deliverable(contract.id, deliverable_id)
        with self._db.connect() as connection:
            submissions = self._submissions.list_for_deliverable(
                connection, deliverable.id
            )
            return [
                (submission, self._decisions.for_submission(connection, submission.id))
                for submission in submissions
            ]

    # -- modificacion -------------------------------------------------------

    def update_deliverable(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        deliverable_id: str,
        *,
        title: object = UNSET,
        description: object = UNSET,
        acceptance_criteria: object = UNSET,
        due_date: object = UNSET,
    ) -> Deliverable:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_update_deliverable(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _DELIVERABLE_ROLES),
                permission="deliverables:update",
                contract_id=contract.id,
            )
        self._ensure_open(contract)
        deliverable = self._load_deliverable(contract.id, deliverable_id)
        if deliverable.status is not DeliverableStatus.PENDING:
            raise ConflictError(
                DELIVERABLE_NOT_PENDING_MESSAGE, code=DELIVERABLE_NOT_PENDING_CODE
            )
        if (
            title is UNSET
            and description is UNSET
            and acceptance_criteria is UNSET
            and due_date is UNSET
        ):
            raise ValidationError("Debe indicar al menos un campo a modificar.")

        new_title = validate_title(title) if title is not UNSET else deliverable.title
        new_description = (
            validate_description(description)
            if description is not UNSET
            else deliverable.description
        )
        new_criteria = (
            validate_criteria(acceptance_criteria)
            if acceptance_criteria is not UNSET
            else deliverable.acceptance_criteria
        )
        new_due_date = (
            validate_due_date(due_date) if due_date is not UNSET else deliverable.due_date
        )
        if (
            new_title == deliverable.title
            and new_description == deliverable.description
            and new_criteria == deliverable.acceptance_criteria
            and new_due_date == deliverable.due_date
        ):
            return deliverable

        now = self._now()
        with self._db.transaction() as connection:
            self._deliverables.update_pending(
                connection,
                deliverable.id,
                title=new_title,
                description=new_description,
                acceptance_criteria=new_criteria,
                due_date=new_due_date,
                updated_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=DeliverableAuditAction.DELIVERABLE_UPDATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="deliverable",
                object_id=deliverable.id,
                metadata={
                    "contract_id": contract.id,
                    "previous_title": deliverable.title,
                    "title": new_title,
                },
            )
        return replace(
            deliverable,
            title=new_title,
            description=new_description,
            acceptance_criteria=new_criteria,
            due_date=new_due_date,
            updated_at=now,
        )

    def submit_deliverable(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        deliverable_id: str,
        *,
        evidence_note: object,
    ) -> Submission:
        contract, is_member = self._load_contract(auth, contract_id)
        if not can_submit_deliverable(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _SUBMIT_ROLES),
                permission="deliverables:submit",
                contract_id=contract.id,
            )
        self._ensure_open(contract)
        deliverable = self._load_deliverable(contract.id, deliverable_id)
        if deliverable.status is DeliverableStatus.ACCEPTED:
            raise ConflictError(
                DELIVERABLE_ACCEPTED_MESSAGE, code=DELIVERABLE_ACCEPTED_CODE
            )
        if deliverable.status is DeliverableStatus.SUBMITTED:
            raise ConflictError(
                AWAITING_DECISION_MESSAGE, code=AWAITING_DECISION_CODE
            )
        note = validate_evidence_note(evidence_note)
        now = self._now()
        with self._db.transaction() as connection:
            latest = self._submissions.latest(connection, deliverable.id)
            submission = Submission(
                id=uuid4().hex,
                deliverable_id=deliverable.id,
                submission_number=(latest.submission_number + 1) if latest else 1,
                submitted_by=auth.user.id,
                submitted_at=now,
                evidence_note=note,
                status=SubmissionStatus.SUBMITTED,
            )
            self._submissions.add(connection, submission)
            self._deliverables.mark_submitted(
                connection, deliverable.id, updated_at=now
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=DeliverableAuditAction.DELIVERABLE_SUBMIT.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="deliverable_submission",
                object_id=submission.id,
                metadata={
                    "contract_id": contract.id,
                    "deliverable_id": deliverable.id,
                    "submission_number": submission.submission_number,
                },
            )
        return submission

    def decide_submission(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        deliverable_id: str,
        submission_id: str,
        *,
        decision: object,
        observations: object = None,
    ) -> tuple[Deliverable, Submission, DeliverableDecision]:
        contract, is_member = self._load_contract(auth, contract_id)
        deliverable = self._load_deliverable(contract.id, deliverable_id)
        submission = self._load_submission(deliverable.id, submission_id)
        is_submitter = submission.submitted_by == auth.user.id
        if not can_decide_deliverable(
            auth.user, is_member=is_member, is_submitter=is_submitter
        ):
            self._deny(
                auth,
                reason=self._decision_reason(
                    is_member=is_member, is_submitter=is_submitter
                ),
                permission="deliverables:decide",
                contract_id=contract.id,
            )
        self._ensure_open(contract)
        if submission.status is not SubmissionStatus.SUBMITTED:
            raise ConflictError(
                SUBMISSION_DECIDED_MESSAGE, code=SUBMISSION_DECIDED_CODE
            )

        parsed = parse_decision(decision)
        valid_observations = validate_observations(
            observations, required=parsed is Decision.REJECTED
        )
        now = self._now()
        record = DeliverableDecision(
            id=uuid4().hex,
            submission_id=submission.id,
            decision=parsed,
            observations=valid_observations,
            decided_by=auth.user.id,
            decided_at=now,
        )
        deliverable_status = status_for_decision(parsed)
        submission_status = submission_status_for_decision(parsed)
        with self._db.transaction() as connection:
            self._decisions.add(connection, record)
            self._submissions.set_status(
                connection, submission.id, status=submission_status
            )
            self._deliverables.set_status(
                connection, deliverable.id, status=deliverable_status, updated_at=now
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=decision_audit_action(parsed).value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="deliverable_decision",
                object_id=record.id,
                metadata={
                    "contract_id": contract.id,
                    "deliverable_id": deliverable.id,
                    "submission_id": submission.id,
                    "submission_number": submission.submission_number,
                },
            )
        return (
            replace(deliverable, status=deliverable_status, updated_at=now),
            replace(submission, status=submission_status),
            record,
        )

    # -- representacion publica --------------------------------------------

    def public(self, deliverable: Deliverable) -> dict[str, object]:
        return deliverable.public_dict(today=self._now().date())

    # -- utilidades ---------------------------------------------------------

    def _load_contract(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> tuple[Contract, bool]:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato no existe.")
            is_member = self._contracts.is_member(
                connection, contract.id, auth.user.id
            )
        return contract, is_member

    def _load_deliverable(
        self, contract_id: str, deliverable_id: str
    ) -> Deliverable:
        with self._db.connect() as connection:
            deliverable = self._deliverables.get(
                connection, contract_id, deliverable_id
            )
        if deliverable is None:
            raise NotFoundError("El entregable no existe.")
        return deliverable

    def _load_submission(
        self, deliverable_id: str, submission_id: str
    ) -> Submission:
        with self._db.connect() as connection:
            submission = self._submissions.get(
                connection, deliverable_id, submission_id
            )
        if submission is None:
            raise NotFoundError("El envio indicado no existe.")
        return submission

    def _require_read(
        self, auth: AuthenticatedSession, contract: Contract, *, is_member: bool
    ) -> None:
        if can_read_contract(auth.user, is_member=is_member):
            return
        self._deny(
            auth,
            reason=ContractDenialReason.NOT_MEMBER,
            permission="deliverables:read",
            contract_id=contract.id,
        )

    def _ensure_open(self, contract: Contract) -> None:
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)

    @staticmethod
    def _validate_version_number(raw: object) -> int:
        if isinstance(raw, bool) or not isinstance(raw, int) or raw < 1:
            raise ValidationError(
                "La version del contrato debe ser un entero positivo."
            )
        return raw

    def _deny(
        self,
        auth: AuthenticatedSession,
        *,
        reason: ContractDenialReason,
        permission: str,
        contract_id: str,
    ) -> None:
        self._authorization.record_denial(
            actor_user_id=auth.user.id,
            reason=reason.value,
            object_type="contract",
            object_id=contract_id,
            permission=permission,
        )
        raise ForbiddenError(FORBIDDEN_MESSAGE)

    def _reason(
        self, auth: AuthenticatedSession, allowed_roles: frozenset[Role]
    ) -> ContractDenialReason:
        if auth.user.role in allowed_roles:
            return ContractDenialReason.NOT_MEMBER
        return ContractDenialReason.ROLE_NOT_ALLOWED

    def _decision_reason(
        self,
        *,
        is_member: bool,
        is_submitter: bool,
    ) -> ContractDenialReason:
        if not is_member:
            return ContractDenialReason.NOT_MEMBER
        if is_submitter:
            return ContractDenialReason.SELF_DECISION
        return ContractDenialReason.ROLE_NOT_ALLOWED
