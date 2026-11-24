-- Migracion 003 - Modulo 3: alcance, entregables y aceptacion (provisional).
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.
-- Trazabilidad: F-05, F-06, F-07, RF-06, RF-07, RF-13, RF-14, RN-03, RN-05,
-- RN-06, DP-04, DP-07.

CREATE TABLE IF NOT EXISTS deliverables (
    id                       TEXT PRIMARY KEY,
    contract_id              TEXT NOT NULL REFERENCES contracts (id),
    contract_version_number  INTEGER NOT NULL CHECK (contract_version_number >= 1),
    title                    TEXT NOT NULL,
    description              TEXT NOT NULL,
    acceptance_criteria_json TEXT NOT NULL,
    due_date                 TEXT,
    status                   TEXT NOT NULL DEFAULT 'pending'
                             CHECK (status IN ('pending', 'submitted', 'accepted', 'rejected')),
    created_by               TEXT NOT NULL REFERENCES users (id),
    created_at               TEXT NOT NULL,
    updated_at               TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_deliverables_contract
    ON deliverables (contract_id, created_at);
CREATE INDEX IF NOT EXISTS idx_deliverables_status
    ON deliverables (status);

-- El entregable no se borra: se cierra por estado (accepted/rejected).
CREATE TRIGGER IF NOT EXISTS deliverables_no_delete
BEFORE DELETE ON deliverables
BEGIN
    SELECT RAISE(ABORT, 'deliverables no admite DELETE: use el estado');
END;

-- Solo se edita contenido mientras el entregable esta pendiente.
CREATE TRIGGER IF NOT EXISTS deliverables_guard_update
BEFORE UPDATE ON deliverables
WHEN OLD.status <> 'pending'
    AND (
        NEW.title IS NOT OLD.title
        OR NEW.description IS NOT OLD.description
        OR NEW.acceptance_criteria_json IS NOT OLD.acceptance_criteria_json
        OR NEW.due_date IS NOT OLD.due_date
        OR NEW.contract_version_number IS NOT OLD.contract_version_number
    )
BEGIN
    SELECT RAISE(ABORT, 'deliverables: solo se edita en estado pending');
END;

-- Transiciones permitidas: pending->submitted, submitted->accepted/rejected,
-- rejected->submitted (reenvio). Sin aceptacion por silencio (DP-07).
CREATE TRIGGER IF NOT EXISTS deliverables_guard_status
BEFORE UPDATE OF status ON deliverables
WHEN NEW.status <> OLD.status
    AND NOT (
        (OLD.status = 'pending' AND NEW.status = 'submitted')
        OR (OLD.status = 'submitted' AND NEW.status IN ('accepted', 'rejected'))
        OR (OLD.status = 'rejected' AND NEW.status = 'submitted')
    )
BEGIN
    SELECT RAISE(ABORT, 'deliverables: transicion de estado no permitida');
END;

-- Envios: el contenido es inmutable; solo se admite el cierre de estado
-- cuando se registra la decision.
CREATE TABLE IF NOT EXISTS deliverable_submissions (
    id                TEXT PRIMARY KEY,
    deliverable_id    TEXT NOT NULL REFERENCES deliverables (id),
    submission_number INTEGER NOT NULL CHECK (submission_number >= 1),
    submitted_by      TEXT NOT NULL REFERENCES users (id),
    submitted_at      TEXT NOT NULL,
    evidence_note     TEXT NOT NULL,
    status            TEXT NOT NULL DEFAULT 'submitted'
                      CHECK (status IN ('submitted', 'accepted', 'rejected')),
    UNIQUE (deliverable_id, submission_number)
);

CREATE INDEX IF NOT EXISTS idx_deliverable_submissions_deliverable
    ON deliverable_submissions (deliverable_id, submission_number);

CREATE TRIGGER IF NOT EXISTS deliverable_submissions_no_delete
BEFORE DELETE ON deliverable_submissions
BEGIN
    SELECT RAISE(ABORT, 'deliverable_submissions no admite DELETE');
END;

CREATE TRIGGER IF NOT EXISTS deliverable_submissions_guard_update
BEFORE UPDATE ON deliverable_submissions
WHEN NOT (
    OLD.status = 'submitted'
    AND NEW.status IN ('accepted', 'rejected')
    AND NEW.id = OLD.id
    AND NEW.deliverable_id = OLD.deliverable_id
    AND NEW.submission_number = OLD.submission_number
    AND NEW.submitted_by = OLD.submitted_by
    AND NEW.submitted_at = OLD.submitted_at
    AND NEW.evidence_note = OLD.evidence_note
)
BEGIN
    SELECT RAISE(ABORT, 'deliverable_submissions: solo se admite el cierre de estado');
END;

-- Decisiones: append-only estricto.
CREATE TABLE IF NOT EXISTS deliverable_decisions (
    id            TEXT PRIMARY KEY,
    submission_id TEXT NOT NULL UNIQUE REFERENCES deliverable_submissions (id),
    decision      TEXT NOT NULL CHECK (decision IN ('accepted', 'rejected')),
    observations  TEXT,
    decided_by    TEXT NOT NULL REFERENCES users (id),
    decided_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_deliverable_decisions_submission
    ON deliverable_decisions (submission_id);

CREATE TRIGGER IF NOT EXISTS deliverable_decisions_no_update
BEFORE UPDATE ON deliverable_decisions
BEGIN
    SELECT RAISE(ABORT, 'deliverable_decisions es append-only: UPDATE no permitido');
END;

CREATE TRIGGER IF NOT EXISTS deliverable_decisions_no_delete
BEFORE DELETE ON deliverable_decisions
BEGIN
    SELECT RAISE(ABORT, 'deliverable_decisions es append-only: DELETE no permitido');
END;
