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

export const INSTALLMENT_KIND_LABELS = {
  advance: "Anticipo",
  installment: "Cuota",
};

export const INSTALLMENT_STATUS_LABELS = {
  pending: "Pendiente",
  reported: "Por confirmar",
  confirmed: "Confirmado",
};

export const PAYMENT_METHOD_LABELS = {
  transfer: "Transferencia bancaria",
  pse: "PSE",
  card: "Tarjeta",
  cash: "Efectivo",
  other: "Otro",
};

export const WARRANTY_STATUS_LABELS = {
  active: "Activa",
  suspended: "Suspendida",
  closed: "Cerrada",
};

export const DEFECT_SEVERITY_LABELS = {
  critical: "Crítica",
  high: "Alta",
  medium: "Media",
  low: "Baja",
};

export const DEFECT_STATUS_LABELS = {
  open: "Abierto",
  in_progress: "En atención",
  fix_submitted: "Corrección enviada",
  verified: "Verificado",
  rejected: "Rechazado",
  closed: "Cerrado",
};

export const CORRECTION_ACTION_LABELS = {
  diagnosis: "Diagnóstico",
  fix_submitted: "Corrección enviada",
  verification_accepted: "Verificación aprobada",
  verification_rejected: "Verificación rechazada",
  defect_rejected: "Defecto rechazado",
  reopened: "Reabierto",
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

export function installmentKindLabel(kind) {
  return INSTALLMENT_KIND_LABELS[kind] || kind || "—";
}

export function installmentStatusLabel(status) {
  return INSTALLMENT_STATUS_LABELS[status] || status || "—";
}

export function paymentMethodLabel(method) {
  return PAYMENT_METHOD_LABELS[method] || method || "—";
}

export function formatMoney(amountOrCents, currency = "COP", { fromCents = false } = {}) {
  const num = Number(amountOrCents);
  if (!Number.isFinite(num)) {
    return "—";
  }
  const value = fromCents ? num / 100 : num;
  const code = currency === "USD" ? "USD" : "COP";
  return new Intl.NumberFormat("es-CO", {
    style: "currency",
    currency: code,
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(value);
}

export function warrantyStatusLabel(status) {
  return WARRANTY_STATUS_LABELS[status] || status || "—";
}

export function defectSeverityLabel(severity) {
  return DEFECT_SEVERITY_LABELS[severity] || severity || "—";
}

export function defectStatusLabel(status) {
  return DEFECT_STATUS_LABELS[status] || status || "—";
}

export function correctionActionLabel(action) {
  return CORRECTION_ACTION_LABELS[action] || action || "—";
}
