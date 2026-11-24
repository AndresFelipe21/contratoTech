-- Migracion 002 - Modulo 2: expediente y versiones (provisional).
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.
-- Trazabilidad: F-03, F-04, RF-03, RF-04, RF-05, RN-01, RN-02.

CREATE TABLE IF NOT EXISTS contracts (
    id                     TEXT PRIMARY KEY,
    code                   TEXT NOT NULL UNIQUE,
    title                  TEXT NOT NULL,
    status                 TEXT NOT NULL DEFAULT 'draft'
                           CHECK (status IN ('draft', 'active', 'closed')),
    current_version_number INTEGER NOT NULL DEFAULT 0
                           CHECK (current_version_number >= 0),
    created_by             TEXT NOT NULL REFERENCES users (id),
    created_at             TEXT NOT NULL,
    updated_at             TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_contracts_status ON contracts (status);
CREATE INDEX IF NOT EXISTS idx_contracts_created_by ON contracts (created_by);

CREATE TABLE IF NOT EXISTS contract_parties (
    id             TEXT PRIMARY KEY,
    contract_id    TEXT NOT NULL REFERENCES contracts (id),
    party_type     TEXT NOT NULL CHECK (party_type IN ('client', 'developer')),
    legal_name     TEXT NOT NULL,
    tax_id         TEXT,
    representative TEXT NOT NULL,
    email          TEXT NOT NULL,
    user_id        TEXT REFERENCES users (id),
    created_at     TEXT NOT NULL,
    UNIQUE (contract_id, party_type, legal_name)
);

CREATE INDEX IF NOT EXISTS idx_contract_parties_contract
    ON contract_parties (contract_id);

CREATE TABLE IF NOT EXISTS contract_members (
    contract_id  TEXT NOT NULL REFERENCES contracts (id),
    user_id      TEXT NOT NULL REFERENCES users (id),
    member_role  TEXT NOT NULL CHECK (member_role IN ('client', 'developer', 'reviewer')),
    created_at   TEXT NOT NULL,
    PRIMARY KEY (contract_id, user_id)
);

CREATE INDEX IF NOT EXISTS idx_contract_members_user ON contract_members (user_id);

-- Versiones inmutables: solo se insertan. El estado vigente vive en
-- contracts.current_version_number y los cambios se registran como eventos.
CREATE TABLE IF NOT EXISTS contract_versions (
    id             TEXT PRIMARY KEY,
    contract_id    TEXT NOT NULL REFERENCES contracts (id),
    version_number INTEGER NOT NULL CHECK (version_number >= 1),
    title          TEXT NOT NULL,
    scope_summary  TEXT NOT NULL,
    content_json   TEXT NOT NULL,
    change_reason  TEXT NOT NULL,
    created_by     TEXT NOT NULL REFERENCES users (id),
    created_at     TEXT NOT NULL,
    UNIQUE (contract_id, version_number)
);

CREATE INDEX IF NOT EXISTS idx_contract_versions_contract
    ON contract_versions (contract_id, version_number);

CREATE TRIGGER IF NOT EXISTS contract_versions_no_update
BEFORE UPDATE ON contract_versions
BEGIN
    SELECT RAISE(ABORT, 'contract_versions es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS contract_versions_no_delete
BEFORE DELETE ON contract_versions
BEGIN
    SELECT RAISE(ABORT, 'contract_versions es append-only: DELETE no permitido');
END;

-- El contrato no se borra: el cierre es por estado.
CREATE TRIGGER IF NOT EXISTS contracts_no_delete
BEFORE DELETE ON contracts
BEGIN
    SELECT RAISE(ABORT, 'contracts no admite DELETE: use el estado closed');
END;

CREATE TABLE IF NOT EXISTS contract_version_events (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    contract_id    TEXT NOT NULL REFERENCES contracts (id),
    version_number INTEGER NOT NULL CHECK (version_number >= 1),
    event_type     TEXT NOT NULL CHECK (event_type IN ('created', 'activated', 'superseded')),
    actor_user_id  TEXT NOT NULL REFERENCES users (id),
    occurred_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_contract_version_events_contract
    ON contract_version_events (contract_id, version_number);

CREATE TRIGGER IF NOT EXISTS contract_version_events_no_update
BEFORE UPDATE ON contract_version_events
BEGIN
    SELECT RAISE(ABORT, 'contract_version_events es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS contract_version_events_no_delete
BEFORE DELETE ON contract_version_events
BEGIN
    SELECT RAISE(ABORT, 'contract_version_events es append-only: DELETE no permitido');
END;
