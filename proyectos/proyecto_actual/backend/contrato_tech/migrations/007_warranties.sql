-- Migracion 006 - Modulo 6: garantias, condiciones de soporte, defectos y correcciones.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.

CREATE TABLE IF NOT EXISTS warranties (
    id                      TEXT PRIMARY KEY,
    contract_id             TEXT NOT NULL REFERENCES contracts (id),
    contract_version_number INTEGER NOT NULL CHECK (contract_version_number >= 1),
    deliverable_id          TEXT REFERENCES deliverables (id),
    title                   TEXT NOT NULL,
    start_date              TEXT NOT NULL,
    end_date                TEXT NOT NULL,
    support_conditions      TEXT NOT NULL,
    support_channels_json   TEXT NOT NULL,
    response_sla_hours      INTEGER NOT NULL CHECK (response_sla_hours >= 1),
    resolution_sla_hours    INTEGER CHECK (resolution_sla_hours IS NULL OR resolution_sla_hours >= 1),
    status                  TEXT NOT NULL DEFAULT 'active'
                            CHECK (status IN ('active', 'suspended', 'closed')),
    created_by              TEXT NOT NULL REFERENCES users (id),
    created_at              TEXT NOT NULL,
    updated_at              TEXT NOT NULL,
    CHECK (end_date >= start_date)
);

CREATE INDEX IF NOT EXISTS idx_warranties_contract
    ON warranties (contract_id, created_at);
CREATE INDEX IF NOT EXISTS idx_warranties_status
    ON warranties (status);

CREATE TRIGGER IF NOT EXISTS warranties_no_delete
BEFORE DELETE ON warranties
BEGIN
    SELECT RAISE(ABORT, 'warranties no admite DELETE: use el estado');
END;

CREATE TABLE IF NOT EXISTS warranty_defects (
    id              TEXT PRIMARY KEY,
    warranty_id     TEXT NOT NULL REFERENCES warranties (id),
    contract_id     TEXT NOT NULL REFERENCES contracts (id),
    deliverable_id  TEXT REFERENCES deliverables (id),
    defect_number   INTEGER NOT NULL CHECK (defect_number >= 1),
    title           TEXT NOT NULL,
    description     TEXT NOT NULL,
    severity        TEXT NOT NULL CHECK (severity IN ('critical', 'high', 'medium', 'low')),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK (status IN ('open', 'in_progress', 'fix_submitted', 'verified', 'rejected', 'closed')),
    reported_by     TEXT NOT NULL REFERENCES users (id),
    reported_at     TEXT NOT NULL,
    updated_at      TEXT NOT NULL,
    UNIQUE (warranty_id, defect_number)
);

CREATE INDEX IF NOT EXISTS idx_warranty_defects_warranty
    ON warranty_defects (warranty_id, defect_number);
CREATE INDEX IF NOT EXISTS idx_warranty_defects_contract
    ON warranty_defects (contract_id, status);

CREATE TRIGGER IF NOT EXISTS warranty_defects_no_delete
BEFORE DELETE ON warranty_defects
BEGIN
    SELECT RAISE(ABORT, 'warranty_defects no admite DELETE: use el estado');
END;

CREATE TABLE IF NOT EXISTS warranty_corrections (
    id                TEXT PRIMARY KEY,
    defect_id         TEXT NOT NULL REFERENCES warranty_defects (id),
    correction_number INTEGER NOT NULL CHECK (correction_number >= 1),
    action_type       TEXT NOT NULL CHECK (
        action_type IN (
            'diagnosis',
            'fix_submitted',
            'verification_accepted',
            'verification_rejected',
            'defect_rejected',
            'reopened'
        )
    ),
    summary           TEXT NOT NULL,
    evidence_note     TEXT,
    created_by        TEXT NOT NULL REFERENCES users (id),
    created_at        TEXT NOT NULL,
    UNIQUE (defect_id, correction_number)
);

CREATE INDEX IF NOT EXISTS idx_warranty_corrections_defect
    ON warranty_corrections (defect_id, correction_number);

CREATE TRIGGER IF NOT EXISTS warranty_corrections_no_update
BEFORE UPDATE ON warranty_corrections
BEGIN
    SELECT RAISE(ABORT, 'warranty_corrections es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS warranty_corrections_no_delete
BEFORE DELETE ON warranty_corrections
BEGIN
    SELECT RAISE(ABORT, 'warranty_corrections es append-only: DELETE no permitido');
END;
