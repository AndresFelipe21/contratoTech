-- Migracion 002 (PostgreSQL / Supabase) - Modulo 2: expediente y versiones.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo de datos.
-- Trazabilidad: F-03, F-04, RF-03, RF-04, RF-05, RN-01, RN-02.

CREATE TABLE IF NOT EXISTS public.contracts (
    id                     TEXT PRIMARY KEY,
    code                   TEXT NOT NULL UNIQUE,
    title                  TEXT NOT NULL,
    status                 TEXT NOT NULL DEFAULT 'draft'
                           CHECK (status IN ('draft', 'active', 'closed')),
    current_version_number INTEGER NOT NULL DEFAULT 0
                           CHECK (current_version_number >= 0),
    created_by             TEXT NOT NULL REFERENCES public.users (id),
    created_at             TEXT NOT NULL,
    updated_at             TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_contracts_status ON public.contracts (status);
CREATE INDEX IF NOT EXISTS idx_contracts_created_by ON public.contracts (created_by);

CREATE TABLE IF NOT EXISTS public.contract_parties (
    id             TEXT PRIMARY KEY,
    contract_id    TEXT NOT NULL REFERENCES public.contracts (id),
    party_type     TEXT NOT NULL CHECK (party_type IN ('client', 'developer')),
    legal_name     TEXT NOT NULL,
    tax_id         TEXT,
    representative TEXT NOT NULL,
    email          TEXT NOT NULL,
    user_id        TEXT REFERENCES public.users (id),
    created_at     TEXT NOT NULL,
    UNIQUE (contract_id, party_type, legal_name)
);

CREATE INDEX IF NOT EXISTS idx_contract_parties_contract
    ON public.contract_parties (contract_id);
CREATE INDEX IF NOT EXISTS idx_contract_parties_user
    ON public.contract_parties (user_id);

CREATE TABLE IF NOT EXISTS public.contract_members (
    contract_id  TEXT NOT NULL REFERENCES public.contracts (id),
    user_id      TEXT NOT NULL REFERENCES public.users (id),
    member_role  TEXT NOT NULL CHECK (member_role IN ('client', 'developer', 'reviewer')),
    created_at   TEXT NOT NULL,
    PRIMARY KEY (contract_id, user_id)
);

CREATE INDEX IF NOT EXISTS idx_contract_members_user ON public.contract_members (user_id);

-- Versiones inmutables: solo se insertan. El estado vigente vive en
-- contracts.current_version_number y los cambios se registran como eventos.
CREATE TABLE IF NOT EXISTS public.contract_versions (
    id             TEXT PRIMARY KEY,
    contract_id    TEXT NOT NULL REFERENCES public.contracts (id),
    version_number INTEGER NOT NULL CHECK (version_number >= 1),
    title          TEXT NOT NULL,
    scope_summary  TEXT NOT NULL,
    content_json   TEXT NOT NULL,
    change_reason  TEXT NOT NULL,
    created_by     TEXT NOT NULL REFERENCES public.users (id),
    created_at     TEXT NOT NULL,
    UNIQUE (contract_id, version_number)
);

CREATE INDEX IF NOT EXISTS idx_contract_versions_contract
    ON public.contract_versions (contract_id, version_number);
CREATE INDEX IF NOT EXISTS idx_contract_versions_created_by
    ON public.contract_versions (created_by);

CREATE OR REPLACE FUNCTION public.contratotech_contract_versions_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'contract_versions es append-only: % no permitido', TG_OP;
END;
$$;

CREATE OR REPLACE TRIGGER contract_versions_no_update
BEFORE UPDATE ON public.contract_versions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_versions_immutable();

CREATE OR REPLACE TRIGGER contract_versions_no_delete
BEFORE DELETE ON public.contract_versions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_versions_immutable();

-- El contrato no se borra en esta etapa: el cierre es por estado.
CREATE OR REPLACE FUNCTION public.contratotech_contracts_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'contracts no admite DELETE: use el estado closed';
END;
$$;

CREATE OR REPLACE TRIGGER contracts_no_delete
BEFORE DELETE ON public.contracts
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contracts_no_delete();

CREATE TABLE IF NOT EXISTS public.contract_version_events (
    id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    contract_id    TEXT NOT NULL REFERENCES public.contracts (id),
    version_number INTEGER NOT NULL CHECK (version_number >= 1),
    event_type     TEXT NOT NULL CHECK (event_type IN ('created', 'activated', 'superseded')),
    actor_user_id  TEXT NOT NULL REFERENCES public.users (id),
    occurred_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_contract_version_events_contract
    ON public.contract_version_events (contract_id, version_number);
CREATE INDEX IF NOT EXISTS idx_contract_version_events_actor
    ON public.contract_version_events (actor_user_id);

CREATE OR REPLACE FUNCTION public.contratotech_contract_version_events_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'contract_version_events es append-only: % no permitido', TG_OP;
END;
$$;

CREATE OR REPLACE TRIGGER contract_version_events_no_update
BEFORE UPDATE ON public.contract_version_events
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_version_events_immutable();

CREATE OR REPLACE TRIGGER contract_version_events_no_delete
BEFORE DELETE ON public.contract_version_events
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_version_events_immutable();

ALTER TABLE public.contracts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contract_parties ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contract_members ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contract_versions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.contract_version_events ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    REVOKE ALL ON TABLE
        public.contracts,
        public.contract_parties,
        public.contract_members,
        public.contract_versions,
        public.contract_version_events
    FROM anon, authenticated;
    REVOKE ALL ON SEQUENCE public.contract_version_events_id_seq FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
