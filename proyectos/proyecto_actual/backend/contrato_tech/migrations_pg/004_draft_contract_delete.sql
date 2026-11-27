-- Migracion 004 (PostgreSQL / Supabase) - Permite eliminar contratos exclusivamente en estado draft.
-- Solo avance: reemplaza los triggers de borrado para habilitar la eliminacion
-- controlada de borradores sin alterar la proteccion de contratos active/closed.

CREATE OR REPLACE FUNCTION public.contratotech_contracts_no_delete()
RETURNS trigger
LANGUAGE plpgsql
SET search_path = ''
AS $$
BEGIN
    IF OLD.status <> 'draft' THEN
        RAISE EXCEPTION 'contracts solo admite DELETE en estado draft';
    END IF;
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER contracts_no_delete
BEFORE DELETE ON public.contracts
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contracts_no_delete();

CREATE OR REPLACE FUNCTION public.contratotech_contract_versions_no_delete()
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
        RAISE EXCEPTION 'contract_versions es append-only: DELETE no permitido';
    END IF;
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER contract_versions_no_delete
BEFORE DELETE ON public.contract_versions
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_versions_no_delete();

CREATE OR REPLACE FUNCTION public.contratotech_contract_version_events_no_delete()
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
        RAISE EXCEPTION 'contract_version_events es append-only: DELETE no permitido';
    END IF;
    RETURN OLD;
END;
$$;

CREATE OR REPLACE TRIGGER contract_version_events_no_delete
BEFORE DELETE ON public.contract_version_events
FOR EACH ROW
EXECUTE FUNCTION public.contratotech_contract_version_events_no_delete();
