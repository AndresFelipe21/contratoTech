"""Casos de uso del modulo 2: expediente y versiones.

- Alta de contrato con partes, miembros y version 1 en borrador.
- Versionado append-only: cada version nueva copia la vigente (o el borrador)
  y exige motivo; la version activa se fija en `contracts.current_version_number`.
- Permisos por rol y por membresia; toda denegacion se audita.
Trazabilidad: F-03, F-04, RF-03, RF-04, RF-05, RN-01, RN-02.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Callable, Mapping, Sequence
from uuid import uuid4

from contrato_tech.application.auth_service import AuthenticatedSession
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.domain.contracts import (
    ALREADY_ACTIVE_CODE,
    ALREADY_ACTIVE_MESSAGE,
    CLOSED_CONTRACT_CODE,
    CLOSED_CONTRACT_MESSAGE,
    HAS_DELIVERABLES_CODE,
    HAS_DELIVERABLES_MESSAGE,
    NOT_DRAFT_CONTRACT_CODE,
    NOT_DRAFT_CONTRACT_MESSAGE,
    Contract,
    ContractAuditAction,
    ContractDenialReason,
    ContractDetail,
    ContractStatus,
    ContractVersion,
    Party,
    VersionEventType,
    can_activate_version,
    can_create_contract,
    can_create_version,
    can_read_contract,
    can_update_contract,
    code_sequence,
    deserialize_content,
    format_contract_code,
    member_role_for,
    parse_contract_status,
    serialize_content,
    validate_change_reason,
    validate_members,
    validate_parties,
    validate_scope_summary,
    validate_title,
)
from contrato_tech.domain.identity import (
    FORBIDDEN_MESSAGE,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    Role,
    UserStatus,
    ValidationError,
)
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import (
    ContractRepository,
    ContractVersionRepository,
)
from contrato_tech.infrastructure.db import Database
from contrato_tech.infrastructure.repositories import AuditRepository, UserRepository

INITIAL_VERSION_REASON = "Version inicial del contrato."

_UPDATE_ROLES = frozenset({Role.ADMIN, Role.CLIENT})
_VERSION_ROLES = frozenset({Role.ADMIN, Role.CLIENT, Role.DEVELOPER})
_ACTIVATE_ROLES = frozenset({Role.ADMIN, Role.CLIENT})


class ContractService:
    def __init__(
        self,
        *,
        db: Database,
        contracts: ContractRepository,
        versions: ContractVersionRepository,
        users: UserRepository,
        audit: AuditRepository,
        authorization: AuthorizationService,
        now: Callable[[], datetime] = utc_now,
    ) -> None:
        self._db = db
        self._contracts = contracts
        self._versions = versions
        self._users = users
        self._audit = audit
        self._authorization = authorization
        self._now = now

    # -- alta ---------------------------------------------------------------

    def create_contract(
        self,
        auth: AuthenticatedSession,
        *,
        title: object,
        scope_summary: object,
        content: object,
        parties: object,
        members: object = None,
    ) -> ContractDetail:
        if not can_create_contract(auth.user):
            self._deny(
                auth,
                reason=ContractDenialReason.ROLE_NOT_ALLOWED,
                permission="contracts:create",
            )

        now = self._now()
        valid_title = validate_title(title)
        valid_scope = validate_scope_summary(scope_summary)
        valid_content = deserialize_content(serialize_content(content))
        valid_parties = validate_parties(parties)
        valid_members = self._prepare_members(auth, validate_members(members))

        contract_id = uuid4().hex
        version = ContractVersion(
            id=uuid4().hex,
            contract_id=contract_id,
            version_number=1,
            title=valid_title,
            scope_summary=valid_scope,
            content=valid_content,
            change_reason=INITIAL_VERSION_REASON,
            created_by=auth.user.id,
            created_at=now,
        )
        party_ids = [uuid4().hex for _ in valid_parties]

        with self._db.transaction() as connection:
            sequence = self._next_sequence(connection, now.year)
            contract = Contract(
                id=contract_id,
                code=format_contract_code(now.year, sequence),
                title=valid_title,
                status=ContractStatus.DRAFT,
                current_version_number=0,
                created_by=auth.user.id,
                created_at=now,
                updated_at=now,
            )
            self._contracts.add(connection, contract)
            self._contracts.add_parties(
                connection, contract.id, valid_parties, ids=party_ids, created_at=now
            )
            self._contracts.add_members(
                connection, contract.id, valid_members, created_at=now
            )
            self._versions.add(connection, version)
            self._versions.add_event(
                connection,
                contract_id=contract.id,
                version_number=1,
                event_type=VersionEventType.CREATED,
                actor_user_id=auth.user.id,
                occurred_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=ContractAuditAction.CONTRACT_CREATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="contract",
                object_id=contract.id,
                metadata={
                    "code": contract.code,
                    "version": 1,
                    "parties": len(valid_parties),
                    "members": len(valid_members),
                },
            )

        return self._detail(contract.id)

    # -- consulta -----------------------------------------------------------

    def list_contracts(
        self,
        auth: AuthenticatedSession,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> tuple[list[Contract], int]:
        include_all = auth.user.role is Role.ADMIN
        with self._db.connect() as connection:
            contracts = self._contracts.list_accessible(
                connection,
                user_id=auth.user.id,
                include_all=include_all,
                limit=limit,
                offset=offset,
            )
            total = self._contracts.count_accessible(
                connection, user_id=auth.user.id, include_all=include_all
            )
        return contracts, total

    def get_contract(self, auth: AuthenticatedSession, contract_id: str) -> ContractDetail:
        contract, is_member = self._load(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        return self._detail(contract.id)

    def list_versions(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> list[ContractVersion]:
        contract, is_member = self._load(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        with self._db.connect() as connection:
            return self._versions.list_for_contract(connection, contract.id)

    def get_version(
        self, auth: AuthenticatedSession, contract_id: str, version_number: int
    ) -> ContractVersion:
        contract, is_member = self._load(auth, contract_id)
        self._require_read(auth, contract, is_member=is_member)
        with self._db.connect() as connection:
            version = self._versions.get(connection, contract.id, version_number)
        if version is None:
            raise NotFoundError("La version indicada no existe.")
        return version

    # -- modificacion -------------------------------------------------------

    def update_contract(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        title: object = None,
        status: object = None,
    ) -> ContractDetail:
        contract, is_member = self._load(auth, contract_id)
        if not can_update_contract(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _UPDATE_ROLES),
                permission="contracts:update",
                contract_id=contract.id,
            )
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)
        if title is None and status is None:
            raise ValidationError("Debe indicar el titulo o el estado a modificar.")

        now = self._now()
        new_title = validate_title(title) if title is not None else contract.title
        new_status = (
            self._parse_status_change(contract, parse_contract_status(status))
            if status is not None
            else contract.status
        )
        if new_title == contract.title and new_status is contract.status:
            return self._detail(contract.id)

        with self._db.transaction() as connection:
            self._contracts.update_metadata(
                connection,
                contract.id,
                title=new_title,
                status=new_status,
                updated_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=ContractAuditAction.CONTRACT_UPDATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="contract",
                object_id=contract.id,
                metadata={
                    "previous_title": contract.title,
                    "title": new_title,
                    "previous_status": contract.status.value,
                    "status": new_status.value,
                },
            )
        return self._detail(contract.id)

    def delete_contract(
        self, auth: AuthenticatedSession, contract_id: str
    ) -> None:
        """Elimina un contrato exclusivamente en estado borrador y sin entregables."""
        contract, is_member = self._load(auth, contract_id)
        can_delete = can_update_contract(auth.user, is_member=is_member) or (
            auth.user.role is Role.DEVELOPER
            and is_member
            and contract.created_by == auth.user.id
        )
        if not can_delete:
            self._deny(
                auth,
                reason=self._reason(auth, _UPDATE_ROLES),
                permission="contracts:delete",
                contract_id=contract.id,
            )
        if contract.status is not ContractStatus.DRAFT:
            raise ConflictError(
                NOT_DRAFT_CONTRACT_MESSAGE, code=NOT_DRAFT_CONTRACT_CODE
            )
        now = self._now()
        with self._db.transaction() as connection:
            if self._contracts.has_deliverables(connection, contract.id):
                raise ConflictError(
                    HAS_DELIVERABLES_MESSAGE, code=HAS_DELIVERABLES_CODE
                )
            self._contracts.delete_draft(connection, contract.id)
            self._audit.append(
                connection,
                occurred_at=now,
                action=ContractAuditAction.CONTRACT_DELETE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="contract",
                object_id=contract.id,
                metadata={"code": contract.code, "title": contract.title},
            )

    def create_version(
        self,
        auth: AuthenticatedSession,
        contract_id: str,
        *,
        change_reason: object,
        title: object = None,
        scope_summary: object = None,
        content: object = None,
    ) -> ContractVersion:
        contract, is_member = self._load(auth, contract_id)
        if not can_create_version(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _VERSION_ROLES),
                permission="contract_versions:create",
                contract_id=contract.id,
            )
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)

        reason = validate_change_reason(change_reason)
        new_title = validate_title(title) if title is not None else None
        new_scope = (
            validate_scope_summary(scope_summary) if scope_summary is not None else None
        )
        new_content = (
            deserialize_content(serialize_content(content)) if content is not None else None
        )
        now = self._now()

        with self._db.transaction() as connection:
            base = (
                self._versions.get(
                    connection, contract.id, contract.current_version_number
                )
                if contract.has_active_version
                else None
            )
            if base is None:
                base = self._versions.latest(connection, contract.id)
            if base is None:
                raise ConflictError(
                    "El contrato no tiene una version base para copiar.",
                    code="missing_base_version",
                )
            version = ContractVersion(
                id=uuid4().hex,
                contract_id=contract.id,
                version_number=base.version_number + 1,
                title=new_title if new_title is not None else base.title,
                scope_summary=new_scope if new_scope is not None else base.scope_summary,
                content=new_content if new_content is not None else dict(base.content),
                change_reason=reason,
                created_by=auth.user.id,
                created_at=now,
            )
            self._versions.add(connection, version)
            self._versions.add_event(
                connection,
                contract_id=contract.id,
                version_number=version.version_number,
                event_type=VersionEventType.CREATED,
                actor_user_id=auth.user.id,
                occurred_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=ContractAuditAction.VERSION_CREATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="contract_version",
                object_id=version.id,
                metadata={
                    "contract_id": contract.id,
                    "version": version.version_number,
                    "base_version": base.version_number,
                },
            )
        return version

    def activate_version(
        self, auth: AuthenticatedSession, contract_id: str, version_number: int
    ) -> tuple[ContractDetail, ContractVersion]:
        contract, is_member = self._load(auth, contract_id)
        if not can_activate_version(auth.user, is_member=is_member):
            self._deny(
                auth,
                reason=self._reason(auth, _ACTIVATE_ROLES),
                permission="contract_versions:activate",
                contract_id=contract.id,
            )
        if contract.is_closed():
            raise ConflictError(CLOSED_CONTRACT_MESSAGE, code=CLOSED_CONTRACT_CODE)
        if contract.current_version_number == version_number:
            raise ConflictError(ALREADY_ACTIVE_MESSAGE, code=ALREADY_ACTIVE_CODE)

        now = self._now()
        with self._db.connect() as connection:
            target = self._versions.get(connection, contract.id, version_number)
        if target is None:
            raise NotFoundError("La version indicada no existe.")

        previous = contract.current_version_number
        with self._db.transaction() as connection:
            if previous > 0:
                self._versions.add_event(
                    connection,
                    contract_id=contract.id,
                    version_number=previous,
                    event_type=VersionEventType.SUPERSEDED,
                    actor_user_id=auth.user.id,
                    occurred_at=now,
                )
            self._contracts.set_current_version(
                connection,
                contract.id,
                version_number=version_number,
                status=ContractStatus.ACTIVE,
                updated_at=now,
                expected_version_number=previous,
            )
            self._versions.add_event(
                connection,
                contract_id=contract.id,
                version_number=version_number,
                event_type=VersionEventType.ACTIVATED,
                actor_user_id=auth.user.id,
                occurred_at=now,
            )
            self._audit.append(
                connection,
                occurred_at=now,
                action=ContractAuditAction.VERSION_ACTIVATE.value,
                result="success",
                actor_user_id=auth.user.id,
                object_type="contract_version",
                object_id=target.id,
                metadata={
                    "contract_id": contract.id,
                    "version": version_number,
                    "previous_version": previous or None,
                },
            )
        return self._detail(contract.id), target

    # -- utilidades ---------------------------------------------------------

    def _load(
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

    def _require_read(
        self, auth: AuthenticatedSession, contract: Contract, *, is_member: bool
    ) -> None:
        if can_read_contract(auth.user, is_member=is_member):
            return
        self._deny(
            auth,
            reason=ContractDenialReason.NOT_MEMBER,
            permission="contracts:read",
            contract_id=contract.id,
        )

    def _deny(
        self,
        auth: AuthenticatedSession,
        *,
        reason: ContractDenialReason,
        permission: str,
        contract_id: str | None = None,
    ) -> None:
        """Registra la denegacion y responde 403 (nunca retorna)."""
        self._authorization.record_denial(
            actor_user_id=auth.user.id,
            reason=reason.value,
            object_type="contract" if contract_id else None,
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

    def _parse_status_change(
        self, contract: Contract, new_status: ContractStatus
    ) -> ContractStatus:
        if new_status is ContractStatus.ACTIVE:
            raise ConflictError(
                "El estado active solo se obtiene activando una version.",
                code="activation_required",
            )
        if new_status is ContractStatus.DRAFT and contract.has_active_version:
            raise ConflictError(
                "No se puede volver a borrador con una version activa.",
                code="active_version_present",
            )
        return new_status

    def _prepare_members(
        self, auth: AuthenticatedSession, members: Sequence[Mapping[str, Any]]
    ) -> list[dict[str, Any]]:
        """Valida usuarios y agrega al creador como miembro si corresponde."""
        prepared = [dict(member) for member in members]
        known = {member["user_id"] for member in prepared}
        automatic = member_role_for(auth.user.role)
        if automatic is not None and auth.user.id not in known:
            prepared.append({"user_id": auth.user.id, "member_role": automatic})
        if not prepared:
            return prepared
        with self._db.connect() as connection:
            for member in prepared:
                user = self._users.get_by_id(connection, member["user_id"])
                if user is None or user.status is not UserStatus.ACTIVE:
                    raise ValidationError(
                        "Alguno de los miembros indicados no existe o no esta activo."
                    )
        return prepared

    def _next_sequence(self, connection, year: int) -> int:
        last = self._contracts.last_code_for_year(connection, year)
        return code_sequence(last) + 1 if last else 1

    def _detail(self, contract_id: str) -> ContractDetail:
        with self._db.connect() as connection:
            contract = self._contracts.get(connection, contract_id)
            if contract is None:
                raise NotFoundError("El contrato no existe.")
            parties: tuple[Party, ...] = tuple(
                self._contracts.parties(connection, contract_id)
            )
            members = tuple(self._contracts.members(connection, contract_id))
        return ContractDetail(contract=contract, parties=parties, members=members)
