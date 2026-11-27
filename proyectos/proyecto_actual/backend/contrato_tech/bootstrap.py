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
from contrato_tech.application.legal_service import LegalService
from contrato_tech.application.payment_service import PaymentService
from contrato_tech.application.user_service import UserService
from contrato_tech.application.warranty_service import WarrantyService
from contrato_tech.config import Settings
from contrato_tech.infrastructure.clock import utc_now
from contrato_tech.infrastructure.contract_repositories import (
    ContractRepository,
    ContractVersionRepository,
)
from contrato_tech.infrastructure.db import Database, PostgresDatabase
from contrato_tech.infrastructure.deliverable_repositories import (
    DecisionRepository,
    DeliverableRepository,
    SubmissionRepository,
)
from contrato_tech.infrastructure.legal_repositories import (
    ConsentRepository,
    PqrsRepository,
    SignatureRepository,
)
from contrato_tech.infrastructure.payment_repositories import PaymentRepository
from contrato_tech.infrastructure.repositories import (
    AuditRepository,
    SessionRepository,
    UserRepository,
)
from contrato_tech.infrastructure.warranty_repositories import (
    CorrectionRepository,
    DefectRepository,
    WarrantyRepository,
)
from contrato_tech.interfaces.http_api import Api


@dataclass(frozen=True)
class Application:
    settings: Settings
    database: Database | PostgresDatabase
    auth: AuthService
    users: UserService
    contracts: ContractService
    deliverables: DeliverableService
    legal: LegalService
    warranties: WarrantyService
    payments: PaymentService
    api: Api


def build_application(
    settings: Settings | None = None,
    *,
    now: Callable[[], datetime] = utc_now,
) -> Application:
    """Crea la aplicacion y aplica las migraciones pendientes."""
    settings = settings or Settings.from_env()
    if settings.uses_postgres():
        assert settings.database_url is not None
        database: Database | PostgresDatabase = PostgresDatabase(
            settings.database_url,
            settings.pg_migrations_dir,
            min_size=settings.pg_pool_min,
            max_size=settings.pg_pool_max,
        )
    else:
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
    legal = LegalService(
        db=database,
        users=users_repo,
        contracts=contracts_repo,
        versions=versions_repo,
        consents=ConsentRepository(),
        signatures=SignatureRepository(),
        pqrs=PqrsRepository(),
        audit=audit_repo,
        authorization=authorization,
        now=now,
    )
    warranties = WarrantyService(
        db=database,
        contracts=contracts_repo,
        versions=versions_repo,
        deliverables=deliverables_repo,
        warranties=WarrantyRepository(),
        defects=DefectRepository(),
        corrections=CorrectionRepository(),
        audit=audit_repo,
        authorization=authorization,
        now=now,
    )
    payments = PaymentService(
        db=database,
        contracts=contracts_repo,
        deliverables=deliverables_repo,
        payments=PaymentRepository(),
        audit=audit_repo,
        authorization=authorization,
        now=now,
    )
    api = Api(
        auth=auth,
        users=users,
        contracts=contracts,
        deliverables=deliverables,
        legal=legal,
        warranties=warranties,
        payments=payments,
        settings=settings,
    )
    return Application(
        settings=settings,
        database=database,
        auth=auth,
        users=users,
        contracts=contracts,
        deliverables=deliverables,
        legal=legal,
        warranties=warranties,
        payments=payments,
        api=api,
    )
