-- Migracion 006 (PostgreSQL / Supabase) - Modulo 5: pagos contractuales.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo.
-- Deslinde legal: registro documental de obligaciones economicas pactadas;
-- ContratoTech no capta, custodia ni intermedia recursos.

CREATE TABLE IF NOT EXISTS public.payment_plans (
    contract_id        TEXT PRIMARY KEY REFERENCES public.contracts (id),
    total_amount_cents BIGINT NOT NULL CHECK (total_amount_cents > 0),
    currency           TEXT NOT NULL CHECK (currency IN ('COP', 'USD')),
    payment_terms      TEXT NOT NULL,
    created_by         TEXT NOT NULL REFERENCES public.users (id),
    created_at         TEXT NOT NULL,
    updated_at         TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_payment_plans_created_by
    ON public.payment_plans (created_by);

CREATE TABLE IF NOT EXISTS public.payment_installments (
    id                    TEXT PRIMARY KEY,
    contract_id           TEXT NOT NULL REFERENCES public.contracts (id),
    installment_number    INTEGER NOT NULL CHECK (installment_number >= 1),
    kind                  TEXT NOT NULL CHECK (kind IN ('advance', 'installment')),
    title                 TEXT NOT NULL,
    amount_cents          BIGINT NOT NULL CHECK (amount_cents > 0),
    due_date              TEXT,
    deliverable_id        TEXT REFERENCES public.deliverables (id),
    status                TEXT NOT NULL DEFAULT 'pending'
                          CHECK (status IN ('pending', 'reported', 'confirmed')),
    payment_reference     TEXT,
    payment_method        TEXT,
    paid_at_date          TEXT,
    report_note           TEXT,
    reported_by           TEXT REFERENCES public.users (id),
    reported_at           TEXT,
    confirmation_note     TEXT,
    confirmed_by          TEXT REFERENCES public.users (id),
    confirmed_at          TEXT,
    last_rejection_reason TEXT,
    last_rejected_by      TEXT REFERENCES public.users (id),
    last_rejected_at      TEXT,
    created_by            TEXT NOT NULL REFERENCES public.users (id),
    created_at            TEXT NOT NULL,
    updated_at            TEXT NOT NULL,
    UNIQUE (contract_id, installment_number)
);

CREATE INDEX IF NOT EXISTS idx_payment_installments_contract
    ON public.payment_installments (contract_id, installment_number);
CREATE INDEX IF NOT EXISTS idx_payment_installments_status
    ON public.payment_installments (status);
CREATE INDEX IF NOT EXISTS idx_payment_installments_deliverable
    ON public.payment_installments (deliverable_id);
CREATE INDEX IF NOT EXISTS idx_payment_installments_reported_by
    ON public.payment_installments (reported_by);
CREATE INDEX IF NOT EXISTS idx_payment_installments_confirmed_by
    ON public.payment_installments (confirmed_by);
CREATE INDEX IF NOT EXISTS idx_payment_installments_rejected_by
    ON public.payment_installments (last_rejected_by);
CREATE INDEX IF NOT EXISTS idx_payment_installments_created_by
    ON public.payment_installments (created_by);

CREATE OR REPLACE FUNCTION public.contratotech_installments_guard_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF OLD.status <> 'pending' THEN
        RAISE EXCEPTION 'payment_installments: solo se elimina en estado pending';
    END IF;
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER payment_installments_no_delete_non_pending
BEFORE DELETE ON public.payment_installments
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_installments_guard_delete();

CREATE OR REPLACE FUNCTION public.contratotech_installments_guard_status()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF NEW.status IS DISTINCT FROM OLD.status AND NOT (
        (OLD.status = 'pending' AND NEW.status = 'reported')
        OR (OLD.status = 'reported' AND NEW.status IN ('confirmed', 'pending'))
    ) THEN
        RAISE EXCEPTION 'payment_installments: transicion de estado no permitida';
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER payment_installments_guard_status
BEFORE UPDATE OF status ON public.payment_installments
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_installments_guard_status();

ALTER TABLE public.payment_plans ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.payment_installments ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    REVOKE ALL ON TABLE
        public.payment_plans,
        public.payment_installments
    FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
