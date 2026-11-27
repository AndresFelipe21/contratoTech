-- Migracion 005 - Modulo 4: cumplimiento normativo, evidencia digital y PQRS.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.
-- Trazabilidad: Const. Arts. 15, 16, 78, 334-335; Ley 1581/2012; Decreto 1377/2013;
-- Ley 527/1999; Decreto 2364/2012; Ley 1480/2011; Ley 2439/2024; Circular SIC 002/2024.

CREATE TABLE IF NOT EXISTS user_consents (
    id             TEXT PRIMARY KEY,
    user_id        TEXT NOT NULL REFERENCES users (id),
    policy_version TEXT NOT NULL,
    purpose        TEXT NOT NULL,
    accepted_at    TEXT NOT NULL,
    ip             TEXT,
    user_agent     TEXT
);

CREATE INDEX IF NOT EXISTS idx_user_consents_user ON user_consents (user_id, accepted_at);

CREATE TRIGGER IF NOT EXISTS user_consents_no_update
BEFORE UPDATE ON user_consents
BEGIN
    SELECT RAISE(ABORT, 'user_consents es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS user_consents_no_delete
BEFORE DELETE ON user_consents
BEGIN
    SELECT RAISE(ABORT, 'user_consents es append-only: DELETE no permitido');
END;

CREATE TABLE IF NOT EXISTS contract_signatures (
    id               TEXT PRIMARY KEY,
    contract_id      TEXT NOT NULL REFERENCES contracts (id),
    version_number   INTEGER NOT NULL CHECK (version_number >= 1),
    user_id          TEXT NOT NULL REFERENCES users (id),
    signer_role      TEXT NOT NULL,
    signer_name      TEXT NOT NULL,
    signer_email     TEXT NOT NULL,
    signature_method TEXT NOT NULL,
    document_hash    TEXT NOT NULL,
    consent_text     TEXT NOT NULL,
    evidence_hash    TEXT NOT NULL,
    ip               TEXT,
    user_agent       TEXT,
    signed_at        TEXT NOT NULL,
    UNIQUE (contract_id, version_number, user_id)
);

CREATE INDEX IF NOT EXISTS idx_contract_signatures_contract
    ON contract_signatures (contract_id, version_number);

CREATE TRIGGER IF NOT EXISTS contract_signatures_no_update
BEFORE UPDATE ON contract_signatures
BEGIN
    SELECT RAISE(ABORT, 'contract_signatures es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS contract_signatures_no_delete
BEFORE DELETE ON contract_signatures
WHEN (SELECT status FROM contracts WHERE id = OLD.contract_id) <> 'draft'
BEGIN
    SELECT RAISE(ABORT, 'contract_signatures es append-only: DELETE no permitido');
END;

CREATE TABLE IF NOT EXISTS pqrs_tickets (
    id            TEXT PRIMARY KEY,
    radicado      TEXT NOT NULL UNIQUE,
    user_id       TEXT NOT NULL REFERENCES users (id),
    contract_id   TEXT REFERENCES contracts (id),
    category      TEXT NOT NULL CHECK (
        category IN (
            'peticion',
            'queja',
            'reclamo_garantia',
            'retracto',
            'reversion_pago',
            'habeas_data',
            'propiedad_intelectual'
        )
    ),
    subject       TEXT NOT NULL,
    description   TEXT NOT NULL,
    status        TEXT NOT NULL DEFAULT 'radicada'
                  CHECK (status IN ('radicada', 'en_tramite', 'resuelta', 'cerrada')),
    response_text TEXT,
    responded_by  TEXT REFERENCES users (id),
    responded_at  TEXT,
    created_at    TEXT NOT NULL,
    updated_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_pqrs_user ON pqrs_tickets (user_id, created_at);
CREATE INDEX IF NOT EXISTS idx_pqrs_status ON pqrs_tickets (status, created_at);

CREATE TRIGGER IF NOT EXISTS pqrs_tickets_no_delete
BEFORE DELETE ON pqrs_tickets
BEGIN
    SELECT RAISE(ABORT, 'pqrs_tickets no admite DELETE: use el estado cerrada');
END;
