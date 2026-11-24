/** Etiquetas y formatos de presentacion en espanol. */

export const ROLE_LABELS = {
  "AC-01": "Administrador",
  "AC-02": "Cliente",
  "AC-03": "Desarrollador",
  "AC-04": "Revisor",
};

export const MEMBER_ROLE_LABELS = {
  client: "Cliente",
  developer: "Desarrollador",
  reviewer: "Revisor",
};

export const CONTRACT_STATUS_LABELS = {
  draft: "Borrador",
  active: "Vigente",
  closed: "Cerrado",
};

export const DELIVERABLE_STATUS_LABELS = {
  pending: "Pendiente",
  submitted: "En revisión",
  accepted: "Aceptado",
  rejected: "Rechazado",
};

export const DECISION_LABELS = {
  accepted: "Aceptado",
  rejected: "Rechazado",
};

export function roleLabel(role) {
  return ROLE_LABELS[role] || role || "Sin rol";
}

export function memberRoleLabel(role) {
  return MEMBER_ROLE_LABELS[role] || role || "—";
}

export function contractStatusLabel(status) {
  return CONTRACT_STATUS_LABELS[status] || status || "—";
}

export function deliverableStatusLabel(status) {
  return DELIVERABLE_STATUS_LABELS[status] || status || "—";
}

export function decisionLabel(decision) {
  return DECISION_LABELS[decision] || decision || "—";
}

export function formatDate(value) {
  if (!value) {
    return "—";
  }
  const date = new Date(`${String(value).slice(0, 10)}T00:00:00`);
  if (Number.isNaN(date.getTime())) {
    return String(value);
  }
  return new Intl.DateTimeFormat("es", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  }).format(date);
}

export function formatDateTime(value) {
  if (!value) {
    return "—";
  }
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) {
    return String(value);
  }
  return new Intl.DateTimeFormat("es", {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(date);
}

export function shortId(value) {
  if (!value) {
    return "—";
  }
  return value.length > 10 ? `${value.slice(0, 8)}…` : value;
}

export function plural(count, singular, pluralForm) {
  return count === 1 ? singular : pluralForm;
}
