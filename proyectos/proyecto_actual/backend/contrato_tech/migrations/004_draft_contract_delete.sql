-- Migracion 004 - Permite eliminar contratos exclusivamente en estado draft.
-- Solo avance: reemplaza los triggers de borrado para habilitar la eliminacion
-- controlada de borradores sin alterar la proteccion de contratos active/closed.

DROP TRIGGER IF EXISTS contracts_no_delete;
CREATE TRIGGER IF NOT EXISTS contracts_no_delete
BEFORE DELETE ON contracts
WHEN OLD.status <> 'draft'
BEGIN
    SELECT RAISE(ABORT, 'contracts solo admite DELETE en estado draft');
END;

DROP TRIGGER IF EXISTS contract_versions_no_delete;
CREATE TRIGGER IF NOT EXISTS contract_versions_no_delete
BEFORE DELETE ON contract_versions
WHEN (SELECT status FROM contracts WHERE id = OLD.contract_id) <> 'draft'
BEGIN
    SELECT RAISE(ABORT, 'contract_versions es append-only: DELETE no permitido');
END;

DROP TRIGGER IF EXISTS contract_version_events_no_delete;
CREATE TRIGGER IF NOT EXISTS contract_version_events_no_delete
BEFORE DELETE ON contract_version_events
WHEN (SELECT status FROM contracts WHERE id = OLD.contract_id) <> 'draft'
BEGIN
    SELECT RAISE(ABORT, 'contract_version_events es append-only: DELETE no permitido');
END;
