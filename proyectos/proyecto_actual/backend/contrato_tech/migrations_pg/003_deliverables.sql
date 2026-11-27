-- Migracion 003 (PostgreSQL / Supabase) - Modulo 3: alcance, entregables y aceptacion.
-- Solo avance: no contiene DROP, DELETE ni ALTER destructivo de datos.
-- Trazabilidad: F-05, F-06, F-07, RF-06, RF-07, RF-13, RF-14, RN-03, RN-05,
-- RN-06, DP-04, DP-07.

CREATE TABLE IF NOT EXISTS public.deliverables (
    id                       TEXT PRIMARY KEY,
    contract_id              TEXT NOT NULL REFERENCES public.contracts (id),
    contract_version_number  INTEGER NOT NULL CHECK (contract_version_number >= 1),
    title                    TEXT NOT NULL,
    description              TEXT NOT NULL,
    acceptance_criteria_json TEXT NOT NULL,
    due_date                 TEXT,
    status                   TEXT NOT NULL DEFAULT 'pending'
                             CHECK (status IN ('pending', 'submitted', 'accepted', 'rejected')),
    created_by               TEXT NOT NULL REFERENCES public.users (id),
    created_at               TEXT NOT NULL,
    updated_at               TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_deliverables_contract
    ON public.deliverables (contract_id, created_at);
CREATE INDEX IF NOT EXISTS idx_deliverables_status
    ON public.deliverables (status);
CREATE INDEX IF NOT EXISTS idx_deliverables_created_by
    ON public.deliverables (created_by);

-- El entregable no se borra: se cierra por estado (accepted/rejected).
CREATE OR REPLACE FUNCTION public.contratotech_deliverables_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'deliverables no admite DELETE: use el estado';
END;
$$;

CREATE OR REPLACE TRIGGER deliverables_no_delete
BEFORE DELETE ON public.deliverables
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_deliverables_no_delete();

-- Solo se edita contenido mientras el entregable esta pendiente.
CREATE OR REPLACE FUNCTION public.contratotech_deliverables_guard_update()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF OLD.status <> 'pending' AND (
        NEW.title IS DISTINCT FROM OLD.title
        OR NEW.description IS DISTINCT FROM OLD.description
        OR NEW.acceptance_criteria_json IS DISTINCT FROM OLD.acceptance_criteria_json
        OR NEW.due_date IS DISTINCT FROM OLD.due_date
        OR NEW.contract_version_number IS DISTINCT FROM OLD.contract_version_number
    ) THEN
        RAISE EXCEPTION 'deliverables: solo se edita en estado pending';
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER deliverables_guard_update
BEFORE UPDATE ON public.deliverables
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_deliverables_guard_update();

-- Transiciones permitidas: pending->submitted, submitted->accepted/rejected,
-- rejected->submitted (reenvio). Sin aceptacion por silencio (DP-07).
CREATE OR REPLACE FUNCTION public.contratotech_deliverables_guard_status()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF NEW.status IS DISTINCT FROM OLD.status AND NOT (
        (OLD.status = 'pending' AND NEW.status = 'submitted')
        OR (OLD.status = 'submitted' AND NEW.status IN ('accepted', 'rejected'))
        OR (OLD.status = 'rejected' AND NEW.status = 'submitted')
    ) THEN
        RAISE EXCEPTION 'deliverables: transicion de estado no permitida';
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER deliverables_guard_status
BEFORE UPDATE OF status ON public.deliverables
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_deliverables_guard_status();

-- Envios: el contenido es inmutable; solo se admite el cierre de estado
-- cuando se registra la decision.
CREATE TABLE IF NOT EXISTS public.deliverable_submissions (
    id                TEXT PRIMARY KEY,
    deliverable_id    TEXT NOT NULL REFERENCES public.deliverables (id),
    submission_number INTEGER NOT NULL CHECK (submission_number >= 1),
    submitted_by      TEXT NOT NULL REFERENCES public.users (id),
    submitted_at      TEXT NOT NULL,
    evidence_note     TEXT NOT NULL,
    status            TEXT NOT NULL DEFAULT 'submitted'
                      CHECK (status IN ('submitted', 'accepted', 'rejected')),
    UNIQUE (deliverable_id, submission_number)
);

CREATE INDEX IF NOT EXISTS idx_deliverable_submissions_deliverable
    ON public.deliverable_submissions (deliverable_id, submission_number);
CREATE INDEX IF NOT EXISTS idx_deliverable_submissions_submitted_by
    ON public.deliverable_submissions (submitted_by);

CREATE OR REPLACE FUNCTION public.contratotech_submissions_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'deliverable_submissions no admite DELETE';
END;
$$;

CREATE OR REPLACE TRIGGER deliverable_submissions_no_delete
BEFORE DELETE ON public.deliverable_submissions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_submissions_no_delete();

CREATE OR REPLACE FUNCTION public.contratotech_submissions_guard_update()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF NOT (
        OLD.status = 'submitted'
        AND NEW.status IN ('accepted', 'rejected')
        AND NEW.id IS NOT DISTINCT FROM OLD.id
        AND NEW.deliverable_id IS NOT DISTINCT FROM OLD.deliverable_id
        AND NEW.submission_number IS NOT DISTINCT FROM OLD.submission_number
        AND NEW.submitted_by IS NOT DISTINCT FROM OLD.submitted_by
        AND NEW.submitted_at IS NOT DISTINCT FROM OLD.submitted_at
        AND NEW.evidence_note IS NOT DISTINCT FROM OLD.evidence_note
    ) THEN
        RAISE EXCEPTION 'deliverable_submissions: solo se admite el cierre de estado';
    END IF;
    RETURN NEW;
END;
$$;

CREATE OR REPLACE TRIGGER deliverable_submissions_guard_update
BEFORE UPDATE ON public.deliverable_submissions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_submissions_guard_update();

-- Decisiones: append-only estricto.
CREATE TABLE IF NOT EXISTS public.deliverable_decisions (
    id            TEXT PRIMARY KEY,
    submission_id TEXT NOT NULL UNIQUE REFERENCES public.deliverable_submissions (id),
    decision      TEXT NOT NULL CHECK (decision IN ('accepted', 'rejected')),
    observations  TEXT,
    decided_by    TEXT NOT NULL REFERENCES public.users (id),
    decided_at    TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_deliverable_decisions_submission
    ON public.deliverable_decisions (submission_id);
CREATE INDEX IF NOT EXISTS idx_deliverable_decisions_decided_by
    ON public.deliverable_decisions (decided_by);

CREATE OR REPLACE FUNCTION public.contratotech_decisions_immutable()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    RAISE EXCEPTION 'deliverable_decisions es append-only: % no permitido', TG_OP;
END;
$$;

CREATE OR REPLACE TRIGGER deliverable_decisions_no_update
BEFORE UPDATE ON public.deliverable_decisions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_decisions_immutable();

CREATE OR REPLACE TRIGGER deliverable_decisions_no_delete
BEFORE DELETE ON public.deliverable_decisions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_decisions_immutable();

ALTER TABLE public.deliverables ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.deliverable_submissions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.deliverable_decisions ENABLE ROW LEVEL SECURITY;

DO $$
BEGIN
    REVOKE ALL ON TABLE
        public.deliverables,
        public.deliverable_submissions,
        public.deliverable_decisions
    FROM anon, authenticated;
EXCEPTION
    WHEN undefined_object THEN NULL;
END;
$$;
