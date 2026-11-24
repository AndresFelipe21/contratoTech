"""Composicion de la aplicacion (raiz de composicion).

Unico lugar donde se conectan infraestructura, casos de uso e interfaz.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Callable

from contrato_tech.application.auth_service import AuthService
from contrato_tech.application.authorization import AuthorizationService
from contrato_tech.application.contract_service import ContractService
from contrato_tech.application.deliverable_service import DeliverableService
from contrato_tech.application.user_service import UserService
from contrato_tech.config import Settings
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
from contrato_tech.infrastructure.repositories import (
    AuditRepository,
    SessionRepository,
    UserRepository,
)
from contrato_tech.interfaces.http_api import Api


@dataclass(frozen=True)
class Application:
    settings: Settings
    database: Database
    auth: AuthService
    users: UserService
    contracts: ContractService
    deliverables: DeliverableService
    api: Api


def build_application(
    settings: Settings | None = None,
    *,
    now: Callable[[], datetime] = utc_now,
) -> Application:
    """Crea la aplicacion y aplica las migraciones pendientes."""
    settings = settings or Settings.from_env()
    database = Database(
        settings.db_path, settings.migrations_dir, timeout=settings.sqlite_timeout
    )
    database.initialize()

    users_repo = UserRepository()
    sessions_repo = SessionRepository()
    audit_repo = AuditRepository()
    contracts_repo = ContractRepository()
    versions_repo = ContractVersionRepository()
    deliverables_repo = DeliverableRepository()
    submissions_repo = SubmissionRepository()
    decisions_repo = DecisionRepository()

    authorization = AuthorizationService(db=database, audit=audit_repo, now=now)
    auth = AuthService(
        db=database,
        users=users_repo,
        sessions=sessions_repo,
        audit=audit_repo,
        settings=settings,
        now=now,
    )
    users = UserService(
        db=database,
        users=users_repo,
        sessions=sessions_repo,
        audit=audit_repo,
        authorization=authorization,
        settings=settings,
        now=now,
    )
    contracts = ContractService(
        db=database,
        contracts=contracts_repo,
        versions=versions_repo,
        users=users_repo,
        audit=audit_repo,
        authorization=authorization,
        now=now,
    )
    deliverables = DeliverableService(
        db=database,
        contracts=contracts_repo,
        versions=versions_repo,
        deliverables=deliverables_repo,
        submissions=submissions_repo,
        decisions=decisions_repo,
        audit=audit_repo,
        authorization=authorization,
        now=now,
    )
    api = Api(
        auth=auth,
        users=users,
        contracts=contracts,
        deliverables=deliverables,
        settings=settings,
    )
    return Application(
        settings=settings,
        database=database,
        auth=auth,
        users=users,
        contracts=contracts,
        deliverables=deliverables,
        api=api,
    )
