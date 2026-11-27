-- Migracion 006 (PostgreSQL / Supabase) - Modulo 6: garantias, condiciones de soporte, defectos y correcciones.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo de datos.

CREATE TABLE IF NOT EXISTS public.warranties (
    id                      TEXT PRIMARY KEY,
    contract_id             TEXT NOT NULL REFERENCES public.contracts (id),
    contract_version_number INTEGER NOT NULL CHECK (contract_version_number >= 1),
    deliverable_id          TEXT REFERENCES public.deliverables (id),
    title                   TEXT NOT NULL,
    start_date              TEXT NOT NULL,
    end_date                TEXT NOT NULL,
    support_conditions      TEXT NOT NULL,
    support_channels_json   TEXT NOT NULL,
    response_sla_hours      INTEGER NOT NULL CHECK (response_sla_hours >= 1),
    resolution_sla_hours    INTEGER CHECK (resolution_sla_hours IS NULL OR resolution_sla_hours >= 1),
    status                  TEXT NOT NULL DEFAULT 'active'
                            CHECK (status IN ('active', 'suspended', 'closed')),
    created_by              TEXT NOT NULL REFERENCES public.users (id),
    created_at              TEXT NOT NULL,
    updated_at              TEXT NOT NULL,
    CHECK (end_date >= start_date)
);

CREATE INDEX IF NOT EXISTS idx_warranties_contract
    ON public.warranties (contract_id, created_at);
CREATE INDEX IF NOT EXISTS idx_warranties_status
    ON public.warranties (status);
CREATE INDEX IF NOT EXISTS idx_warranties_created_by
    ON public.warranties (created_by);

CREATE OR REPLACE FUNCTION public.contratotech_warranties_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'warranties no admite DELETE: use el estado';
END;
$$;

DROP TRIGGER IF EXISTS warranties_no_delete ON public.warranties;
CREATE TRIGGER warranties_no_delete
BEFORE DELETE ON public.warranties
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_warranties_no_delete();

CREATE TABLE IF NOT EXISTS public.warranty_defects (
    id              TEXT PRIMARY KEY,
    warranty_id     TEXT NOT NULL REFERENCES public.warranties (id),
    contract_id     TEXT NOT NULL REFERENCES public.contracts (id),
    deliverable_id  TEXT REFERENCES public.deliverables (id),
    defect_number   INTEGER NOT NULL CHECK (defect_number >= 1),
    title           TEXT NOT NULL,
    description     TEXT NOT NULL,
    severity        TEXT NOT NULL CHECK (severity IN ('critical', 'high', 'medium', 'low')),
    status          TEXT NOT NULL DEFAULT 'open'
                    CHECK (status IN ('open', 'in_progress', 'fix_submitted', 'verified', 'rejected', 'closed')),
    reported_by     TEXT NOT NULL REFERENCES public.users (id),
    reported_at     TEXT NOT NULL,
    updated_at      TEXT NOT NULL,
    UNIQUE (warranty_id, defect_number)
);

CREATE INDEX IF NOT EXISTS idx_warranty_defects_warranty
    ON public.warranty_defects (warranty_id, defect_number);
CREATE INDEX IF NOT EXISTS idx_warranty_defects_contract
    ON public.warranty_defects (contract_id, status);
CREATE INDEX IF NOT EXISTS idx_warranty_defects_reported_by
    ON public.warranty_defects (reported_by);

CREATE OR REPLACE FUNCTION public.contratotech_warranty_defects_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'warranty_defects no admite DELETE: use el estado';
END;
$$;

DROP TRIGGER IF EXISTS warranty_defects_no_delete ON public.warranty_defects;
CREATE TRIGGER warranty_defects_no_delete
BEFORE DELETE ON public.warranty_defects
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_warranty_defects_no_delete();

CREATE TABLE IF NOT EXISTS public.warranty_corrections (
    id                TEXT PRIMARY KEY,
    defect_id         TEXT NOT NULL REFERENCES public.warranty_defects (id),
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
    created_by        TEXT NOT NULL REFERENCES public.users (id),
    created_at        TEXT NOT NULL,
    UNIQUE (defect_id, correction_number)
);

CREATE INDEX IF NOT EXISTS idx_warranty_corrections_defect
    ON public.warranty_corrections (defect_id, correction_number);
CREATE INDEX IF NOT EXISTS idx_warranty_corrections_created_by
    ON public.warranty_corrections (created_by);

CREATE OR REPLACE FUNCTION public.contratotech_warranty_corrections_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'warranty_corrections es append-only: % no permitido', TG_OP;
END;
$$;

DROP TRIGGER IF EXISTS warranty_corrections_no_update ON public.warranty_corrections;
CREATE TRIGGER warranty_corrections_no_update
BEFORE UPDATE ON public.warranty_corrections
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_warranty_corrections_immutable();

DROP TRIGGER IF EXISTS warranty_corrections_no_delete ON public.warranty_corrections;
CREATE TRIGGER warranty_corrections_no_delete
BEFORE DELETE ON public.warranty_corrections
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_warranty_corrections_immutable();
