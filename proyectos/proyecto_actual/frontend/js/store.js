/** Estado de sesion compartido por las vistas. */

import { setCsrfToken } from "./api.js";

export const state = {
  user: null,
  csrfToken: null,
  session: null,
};

export function setSession(payload) {
  if (!payload || !payload.user) {
    throw new Error("Respuesta de sesión inválida.");
  }
  state.user = payload.user;
  state.csrfToken = payload.csrf_token || null;
  state.session = payload.session || null;
  setCsrfToken(state.csrfToken);
}

export function clearSession() {
  state.user = null;
  state.csrfToken = null;
  state.session = null;
  setCsrfToken(null);
}

export function isAuthenticated() {
  return Boolean(state.user);
}
