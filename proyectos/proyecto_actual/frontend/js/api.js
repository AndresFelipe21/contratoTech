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
    if (response.status === 401 && path !== "/auth/login") {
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
  logout: () => request("POST", "/auth/logout"),
  me: () => request("GET", "/auth/me"),

  listUsers: (query) => request("GET", "/users", { query }),
  createUser: (data) => request("POST", "/users", { body: data }),
  updateUser: (userId, data) =>
    request("PATCH", `/users/${id(userId)}`, { body: data }),

  listContracts: (query) => request("GET", "/contracts", { query }),
  createContract: (data) => request("POST", "/contracts", { body: data }),
  getContract: (contractId) =>
    request("GET", `/contracts/${id(contractId)}`),
  updateContract: (contractId, data) =>
    request("PATCH", `/contracts/${id(contractId)}`, { body: data }),

  listVersions: (contractId) =>
    request("GET", `/contracts/${id(contractId)}/versions`),
  getVersion: (contractId, number) =>
    request("GET", `/contracts/${id(contractId)}/versions/${Number(number)}`),
  createVersion: (contractId, data) =>
    request("POST", `/contracts/${id(contractId)}/versions`, { body: data }),
  activateVersion: (contractId, number) =>
    request("POST", `/contracts/${id(contractId)}/versions/${Number(number)}/activate`),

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
};
