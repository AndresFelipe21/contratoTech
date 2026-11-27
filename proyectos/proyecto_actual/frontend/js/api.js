/** Cliente de la API `/api/v1` del backend local. */

const API_BASE = "/api/v1";

export class ApiError extends Error {
  constructor(status, code, message) {
    super(message || "Error de la API.");
    this.name = "ApiError";
    this.status = status;
    this.code = code;
  }
}

let csrfToken = null;

export function setCsrfToken(token) {
  csrfToken = token || null;
}

async function request(method, path, { body, query } = {}) {
  const url = new URL(`${API_BASE}${path}`, window.location.origin);
  if (query) {
    for (const [key, value] of Object.entries(query)) {
      if (value !== undefined && value !== null && value !== "") {
        url.searchParams.set(key, String(value));
      }
    }
  }

  const headers = { Accept: "application/json" };
  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
  }
  if (csrfToken && method !== "GET") {
    headers["X-CSRF-Token"] = csrfToken;
  }

  let response;
  try {
    response = await fetch(url, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
      credentials: "same-origin",
      cache: "no-store",
    });
  } catch {
    throw new ApiError(
      0,
      "network_error",
      "No se pudo conectar con el servidor local. Verifique que el backend esté en ejecución."
    );
  }

  const text = await response.text();
  let payload = null;
  if (text) {
    try {
      payload = JSON.parse(text);
    } catch {
      payload = null;
    }
  }

  if (!response.ok) {
    const detail = payload && payload.error ? payload.error : {};
    if (
      response.status === 401 &&
      path !== "/auth/login" &&
      path !== "/auth/register"
    ) {
      window.dispatchEvent(new CustomEvent("contratotech:session-expired"));
    }
    throw new ApiError(
      response.status,
      detail.code || "http_error",
      detail.message || `Error HTTP ${response.status}.`
    );
  }
  return payload;
}

const id = (value) => encodeURIComponent(value);

export const api = {
  health: () => request("GET", "/health"),
  login: (email, password) =>
    request("POST", "/auth/login", { body: { email, password } }),
  register: (data) => request("POST", "/auth/register", { body: data }),
  logout: () => request("POST", "/auth/logout"),
  me: () => request("GET", "/auth/me"),
  updateProfile: (data) => request("PATCH", "/auth/me", { body: data }),
  exportMyData: () => request("GET", "/auth/me/export"),
  legalNotices: () => request("GET", "/legal/notices"),
  verifyAudit: () => request("GET", "/audit/verify"),

  listPqrs: (query) => request("GET", "/pqrs", { query }),
  createPqrs: (data) => request("POST", "/pqrs", { body: data }),
  getPqrs: (ticketId) => request("GET", `/pqrs/${id(ticketId)}`),
  respondPqrs: (ticketId, data) =>
    request("PATCH", `/pqrs/${id(ticketId)}`, { body: data }),

  listUsers: (query) => request("GET", "/users", { query }),
  createUser: (data) => request("POST", "/users", { body: data }),
  updateUser: (userId, data) =>
    request("PATCH", `/users/${id(userId)}`, { body: data }),

  listContracts: (query) => request("GET", "/contracts", { query }),
  listClauses: () => request("GET", "/contracts/clauses"),
  createContract: (data) => request("POST", "/contracts", { body: data }),
  getContract: (contractId) =>
    request("GET", `/contracts/${id(contractId)}`),
  updateContract: (contractId, data) =>
    request("PATCH", `/contracts/${id(contractId)}`, { body: data }),
  deleteContract: (contractId) =>
    request("DELETE", `/contracts/${id(contractId)}`),

  listVersions: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/versions`),
  getVersion: (contractId, number) =>
    request("GET", `/contracts/${id(contractId)}/versions/${Number(number)}`),
  createVersion: (contractId, data) =>
    request("POST", `/contracts/${id(contractId)}/versions`, { body: data }),
  activateVersion: (contractId, number) =>
    request("POST", `/contracts/${id(contractId)}/versions/${Number(number)}/activate`),
  legalCheck: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/legal-check`),
  listVersionSignatures: (contractId, number) =>
    request("GET", `/contracts/${id(contractId)}/versions/${Number(number)}/signatures`),
  signVersion: (contractId, number, data) =>
    request("POST", `/contracts/${id(contractId)}/versions/${Number(number)}/sign`, {
      body: data,
    }),

  listDeliverables: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/deliverables`),
  createDeliverable: (contractId, data) =>
    request("POST", `/contracts/${id(contractId)}/deliverables`, { body: data }),
  getDeliverable: (contractId, deliverableId) =>
    request(
      "GET",
      `/contracts/${id(contractId)}/deliverables/${id(deliverableId)}`
    ),
  updateDeliverable: (contractId, deliverableId, data) =>
    request(
      "PATCH",
      `/contracts/${id(contractId)}/deliverables/${id(deliverableId)}`,
      { body: data }
    ),
  listSubmissions: (contractId, deliverableId) =>
    request(
      "GET",
      `/contracts/${id(contractId)}/deliverables/${id(deliverableId)}/submissions`
    ),
  submitDeliverable: (contractId, deliverableId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/deliverables/${id(deliverableId)}/submissions`,
      { body: data }
    ),
  decideSubmission: (contractId, deliverableId, submissionId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/deliverables/${id(deliverableId)}/submissions/${id(
        submissionId
      )}/decision`,
      { body: data }
    ),

  getPayments: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/payments`),
  savePaymentPlan: (contractId, data) =>
    request("PUT", `/contracts/${id(contractId)}/payments/plan`, { body: data }),
  createInstallment: (contractId, data) =>
    request("POST", `/contracts/${id(contractId)}/payments/installments`, {
      body: data,
    }),
  updateInstallment: (contractId, installmentId, data) =>
    request(
      "PATCH",
      `/contracts/${id(contractId)}/payments/installments/${id(installmentId)}`,
      { body: data }
    ),
  deleteInstallment: (contractId, installmentId) =>
    request(
      "DELETE",
      `/contracts/${id(contractId)}/payments/installments/${id(installmentId)}`
    ),
  reportInstallment: (contractId, installmentId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/payments/installments/${id(installmentId)}/report`,
      { body: data }
    ),
  confirmInstallment: (contractId, installmentId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/payments/installments/${id(installmentId)}/confirm`,
      { body: data }
    ),

  listWarranties: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/warranties`),
  createWarranty: (contractId, data) =>
    request("POST", `/contracts/${id(contractId)}/warranties`, { body: data }),
  updateWarranty: (contractId, warrantyId, data) =>
    request(
      "PATCH",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}`,
      { body: data }
    ),
  listWarrantyDefects: (contractId, warrantyId) =>
    request(
      "GET",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}/defects`
    ),
  reportWarrantyDefect: (contractId, warrantyId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}/defects`,
      { body: data }
    ),
  listDefectCorrections: (contractId, warrantyId, defectId) =>
    request(
      "GET",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}/defects/${id(
        defectId
      )}/corrections`
    ),
  addDefectCorrection: (contractId, warrantyId, defectId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}/defects/${id(
        defectId
      )}/corrections`,
      { body: data }
    ),
  verifyDefectCorrection: (contractId, warrantyId, defectId, data) =>
    request(
      "POST",
      `/contracts/${id(contractId)}/warranties/${id(warrantyId)}/defects/${id(
        defectId
      )}/verify`,
      { body: data }
    ),
};
