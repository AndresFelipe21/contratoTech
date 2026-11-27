-- Migracion 006 - Modulo 5: pagos contractuales, anticipos, cuotas y seguimiento.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.
-- Deslinde legal: registro documental de obligaciones economicas pactadas;
-- ContratoTech no capta, custodia ni intermedia recursos.

CREATE TABLE IF NOT EXISTS payment_plans (
    contract_id        TEXT PRIMARY KEY REFERENCES contracts (id),
    total_amount_cents INTEGER NOT NULL CHECK (total_amount_cents > 0),
    currency           TEXT NOT NULL CHECK (currency IN ('COP', 'USD')),
    payment_terms      TEXT NOT NULL,
    created_by         TEXT NOT NULL REFERENCES users (id),
    created_at         TEXT NOT NULL,
    updated_at         TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS payment_installments (
    id                    TEXT PRIMARY KEY,
    contract_id           TEXT NOT NULL REFERENCES contracts (id),
    installment_number    INTEGER NOT NULL CHECK (installment_number >= 1),
    kind                  TEXT NOT NULL CHECK (kind IN ('advance', 'installment')),
    title                 TEXT NOT NULL,
    amount_cents          INTEGER NOT NULL CHECK (amount_cents > 0),
    due_date              TEXT,
    deliverable_id        TEXT REFERENCES deliverables (id),
    status                TEXT NOT NULL DEFAULT 'pending'
                          CHECK (status IN ('pending', 'reported', 'confirmed')),
    payment_reference     TEXT,
    payment_method        TEXT,
    paid_at_date          TEXT,
    report_note           TEXT,
    reported_by           TEXT REFERENCES users (id),
    reported_at           TEXT,
    confirmation_note     TEXT,
    confirmed_by          TEXT REFERENCES users (id),
    confirmed_at          TEXT,
    last_rejection_reason TEXT,
    last_rejected_by      TEXT REFERENCES users (id),
    last_rejected_at      TEXT,
    created_by            TEXT NOT NULL REFERENCES users (id),
    created_at            TEXT NOT NULL,
    updated_at            TEXT NOT NULL,
    UNIQUE (contract_id, installment_number)
);

CREATE INDEX IF NOT EXISTS idx_payment_installments_contract
    ON payment_installments (contract_id, installment_number);
CREATE INDEX IF NOT EXISTS idx_payment_installments_status
    ON payment_installments (status);
CREATE INDEX IF NOT EXISTS idx_payment_installments_deliverable
    ON payment_installments (deliverable_id);

-- Solo se permite eliminar cuotas en estado pending.
CREATE TRIGGER IF NOT EXISTS payment_installments_no_delete_non_pending
BEFORE DELETE ON payment_installments
WHEN OLD.status <> 'pending'
BEGIN
    SELECT RAISE(ABORT, 'payment_installments: solo se elimina en estado pending');
END;

-- Transiciones permitidas: pending->reported, reported->confirmed/pending.
CREATE TRIGGER IF NOT EXISTS payment_installments_guard_status
BEFORE UPDATE OF status ON payment_installments
WHEN NEW.status <> OLD.status
    AND NOT (
        (OLD.status = 'pending' AND NEW.status = 'reported')
        OR (OLD.status = 'reported' AND NEW.status IN ('confirmed', 'pending'))
    )
BEGIN
    SELECT RAISE(ABORT, 'payment_installments: transicion de estado no permitida');
END;
