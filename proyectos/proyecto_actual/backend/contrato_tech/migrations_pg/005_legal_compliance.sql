-- Migracion 005 (PostgreSQL / Supabase) - Modulo 4: cumplimiento normativo, evidencia digital y PQRS.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo de datos.
-- Trazabilidad: Const. Arts. 15, 16, 78, 334-335; Ley 1581/2012; Decreto 1377/2013;
-- Ley 527/1999; Decreto 2364/2012; Ley 1480/2011; Ley 2439/2024; Circular SIC 002/2024.

CREATE TABLE IF NOT EXISTS public.user_consents (
    id             TEXT PRIMARY KEY,
    user_id        TEXT NOT NULL REFERENCES public.users (id),
    policy_version TEXT NOT NULL,
    purpose        TEXT NOT NULL,
    accepted_at    TEXT NOT NULL,
    ip             TEXT,
    user_agent     TEXT
);

CREATE INDEX IF NOT EXISTS idx_user_consents_user
    ON public.user_consents (user_id, accepted_at);

CREATE OR REPLACE FUNCTION public.contratotech_user_consents_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'user_consents es append-only: % no permitido', TG_OP;
END;
$$;

DROP TRIGGER IF EXISTS user_consents_no_update ON public.user_consents;
CREATE TRIGGER user_consents_no_update
BEFORE UPDATE ON public.user_consents
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_user_consents_immutable();

DROP TRIGGER IF EXISTS user_consents_no_delete ON public.user_consents;
CREATE TRIGGER user_consents_no_delete
BEFORE DELETE ON public.user_consents
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_user_consents_immutable();

CREATE TABLE IF NOT EXISTS public.contract_signatures (
    id               TEXT PRIMARY KEY,
    contract_id      TEXT NOT NULL REFERENCES public.contracts (id),
    version_number   INTEGER NOT NULL CHECK (version_number >= 1),
    user_id          TEXT NOT NULL REFERENCES public.users (id),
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
    ON public.contract_signatures (contract_id, version_number);

CREATE OR REPLACE FUNCTION public.contratotech_contract_signatures_no_update()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'contract_signatures es append-only: UPDATE no permitido';
END;
$$;

DROP TRIGGER IF EXISTS contract_signatures_no_update ON public.contract_signatures;
CREATE TRIGGER contract_signatures_no_update
BEFORE UPDATE ON public.contract_signatures
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_signatures_no_update();

CREATE OR REPLACE FUNCTION public.contratotech_contract_signatures_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
DECLARE
    contract_status TEXT;
BEGIN
    SELECT status INTO contract_status
    FROM public.contracts
    WHERE id = OLD.contract_id;

    IF contract_status IS DISTINCT FROM 'draft' THEN
        RAISE EXCEPTION 'contract_signatures es append-only: DELETE no permitido';
    END IF;
    RETURN OLD;
END;
$$;

DROP TRIGGER IF EXISTS contract_signatures_no_delete ON public.contract_signatures;
CREATE TRIGGER contract_signatures_no_delete
BEFORE DELETE ON public.contract_signatures
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_signatures_no_delete();

CREATE TABLE IF NOT EXISTS public.pqrs_tickets (
    id            TEXT PRIMARY KEY,
    radicado      TEXT NOT NULL UNIQUE,
    user_id       TEXT NOT NULL REFERENCES public.users (id),
    contract_id   TEXT REFERENCES public.contracts (id),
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
    responded_by  TEXT REFERENCES public.users (id),
    responded_at  TEXT,
    created_at    TEXT NOT NULL,
    updated_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_pqrs_user ON public.pqrs_tickets (user_id, created_at);
CREATE INDEX IF NOT EXISTS idx_pqrs_status ON public.pqrs_tickets (status, created_at);

CREATE OR REPLACE FUNCTION public.contratotech_pqrs_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'pqrs_tickets no admite DELETE: use el estado cerrada';
END;
$$;

DROP TRIGGER IF EXISTS pqrs_tickets_no_delete ON public.pqrs_tickets;
CREATE TRIGGER pqrs_tickets_no_delete
BEFORE DELETE ON public.pqrs_tickets
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_pqrs_no_delete();

ALTER TABLE public.user_consents ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contract_signatures ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.pqrs_tickets ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    REVOKE ALL ON TABLE public.user_consents FROM anon, authenticated;
    REVOKE ALL ON TABLE public.contract_signatures FROM anon, authenticated;
    REVOKE ALL ON TABLE public.pqrs_tickets FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
