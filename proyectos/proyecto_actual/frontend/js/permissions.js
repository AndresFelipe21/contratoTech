/**
 * Reglas de visibilidad de la interfaz.
 *
 * Reflejan los permisos del backend (modulos 1 a 3) para ocultar acciones que
 * serian denegadas. La decision final siempre la toma el backend: si una accion
 * se ejecuta y el servidor responde 403, la interfaz muestra el error.
 */

export const ROLE = {
  ADMIN: "AC-01",
  CLIENT: "AC-02",
  DEVELOPER: "AC-03",
  REVIEWER: "AC-04",
};

export function isAdmin(user) {
  return Boolean(user) && user.role === ROLE.ADMIN;
}

export function isMember(contract, userId) {
  if (!contract || !Array.isArray(contract.members) || !userId) {
    return false;
  }
  return contract.members.some((member) => member.user_id === userId);
}

export function canManageUsers(user) {
  return isAdmin(user);
}

export function canCreateContract(user) {
  return Boolean(user) && [ROLE.ADMIN, ROLE.CLIENT, ROLE.DEVELOPER].includes(user.role);
}

export function canUpdateContract(user, contract) {
  if (!user) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return user.role === ROLE.CLIENT && isMember(contract, user.id);
}

export function canDeleteContract(user, contract) {
  return (
    Boolean(contract) &&
    contract.status === "draft" &&
    canUpdateContract(user, contract)
  );
}

export function canCreateVersion(user, contract) {
  if (!user) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return [ROLE.CLIENT, ROLE.DEVELOPER].includes(user.role) && isMember(contract, user.id);
}

export function canActivateVersion(user, contract) {
  if (!user) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return user.role === ROLE.CLIENT && isMember(contract, user.id);
}

export function canCreateDeliverable(user, contract) {
  if (!user) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return [ROLE.CLIENT, ROLE.DEVELOPER].includes(user.role) && isMember(contract, user.id);
}

export function canUpdateDeliverable(user, contract, deliverable) {
  return (
    canCreateDeliverable(user, contract) &&
    Boolean(deliverable) &&
    deliverable.status === "pending"
  );
}

export function canSubmitDeliverable(user, contract) {
  if (!user || !isMember(contract, user.id)) {
    return false;
  }
  return [ROLE.ADMIN, ROLE.DEVELOPER].includes(user.role);
}

export function canDecideDeliverable(user, contract, submission) {
  if (!user || !submission) {
    return false;
  }
  return (
    user.role === ROLE.CLIENT &&
    isMember(contract, user.id) &&
    submission.status === "submitted" &&
    submission.submitted_by !== user.id
  );
}

export function canManagePayments(user, contract) {
  if (!user) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return user.role === ROLE.CLIENT && isMember(contract, user.id);
}

export function canReportPayment(user, contract) {
  return canManagePayments(user, contract);
}

export function canConfirmPayment(user, contract, installment) {
  if (!user || !installment) {
    return false;
  }
  if (installment.reported_by && installment.reported_by === user.id) {
    return false;
  }
  if (user.role === ROLE.ADMIN) {
    return true;
  }
  return user.role === ROLE.DEVELOPER && isMember(contract, user.id);
}

export function canManageWarranty(user, contract) {
  return canCreateDeliverable(user, contract);
}

export function canReportDefect(user, contract) {
  return canCreateDeliverable(user, contract);
}

export function canSubmitCorrection(user, contract) {
  return canSubmitDeliverable(user, contract);
}

export function canVerifyCorrection(user, contract) {
  if (!user) {
    return false;
  }
  return user.role === ROLE.CLIENT && isMember(contract, user.id);
}
