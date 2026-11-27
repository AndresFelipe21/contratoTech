-- Migracion 001 (PostgreSQL / Supabase) - Modulo 1: identidad y acceso.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo de datos.
-- Trazabilidad: RF-01, RF-02, RN-11, DP-25, F-01, F-02, F-22.1.

CREATE TABLE IF NOT EXISTS public.users (
    id                  TEXT PRIMARY KEY,
    email               TEXT NOT NULL,
    display_name        TEXT NOT NULL,
    password_hash       TEXT NOT NULL,
    password_salt       TEXT NOT NULL,
    password_iterations INTEGER NOT NULL CHECK (password_iterations > 0),
    role                TEXT NOT NULL CHECK (role IN ('AC-01', 'AC-02', 'AC-03', 'AC-04')),
    status              TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'disabled')),
    failed_attempts     INTEGER NOT NULL DEFAULT 0 CHECK (failed_attempts >= 0),
    locked_until        TEXT,
    created_at          TEXT NOT NULL,
    updated_at          TEXT NOT NULL
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email_lower
    ON public.users (LOWER(email));

CREATE TABLE IF NOT EXISTS public.sessions (
    id                  TEXT PRIMARY KEY,
    user_id             TEXT NOT NULL REFERENCES public.users (id),
    token_hash          TEXT NOT NULL UNIQUE,
    created_at          TEXT NOT NULL,
    last_seen_at        TEXT NOT NULL,
    idle_expires_at     TEXT NOT NULL,
    absolute_expires_at TEXT NOT NULL,
    ip                  TEXT,
    user_agent          TEXT,
    revoked_at          TEXT
);

CREATE INDEX IF NOT EXISTS idx_sessions_user_id ON public.sessions (user_id);
CREATE INDEX IF NOT EXISTS idx_sessions_active ON public.sessions (revoked_at, idle_expires_at);

-- Bitacora append-only con hash encadenado (TD-06).
CREATE TABLE IF NOT EXISTS public.audit_log (
    id             BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    occurred_at    TEXT NOT NULL,
    actor_user_id  TEXT,
    action         TEXT NOT NULL,
    object_type    TEXT,
    object_id      TEXT,
    result         TEXT NOT NULL,
    metadata_json  TEXT NOT NULL DEFAULT '{}',
    prev_hash      TEXT NOT NULL,
    entry_hash     TEXT NOT NULL UNIQUE
);

CREATE INDEX IF NOT EXISTS idx_audit_occurred_at ON public.audit_log (occurred_at);
CREATE INDEX IF NOT EXISTS idx_audit_actor ON public.audit_log (actor_user_id);

CREATE OR REPLACE FUNCTION public.contratotech_audit_log_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'audit_log es append-only: % no permitido', TG_OP;
END;
$$;

CREATE OR REPLACE TRIGGER audit_log_no_update
BEFORE UPDATE ON public.audit_log
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_audit_log_immutable();

CREATE OR REPLACE TRIGGER audit_log_no_delete
BEFORE DELETE ON public.audit_log
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_audit_log_immutable();

ALTER TABLE public.users ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.sessions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.audit_log ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    REVOKE ALL ON TABLE public.users, public.sessions, public.audit_log FROM anon, authenticated;
    REVOKE ALL ON SEQUENCE public.audit_log_id_seq FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
