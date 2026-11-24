/** Vista de inicio de sesion. */

import { api, ApiError } from "../api.js";
import { alertBox, field } from "../components.js";
import { el } from "../dom.js";

export function renderLogin({ onSuccess }) {
  const errorBox = el("div");
  const email = el("input", {
    class: "input",
    type: "email",
    name: "email",
    attrs: { autocomplete: "username", required: true, autofocus: true },
  });
  const password = el("input", {
    class: "input",
    type: "password",
    name: "password",
    attrs: { autocomplete: "current-password", required: true },
  });
  const submit = el(
    "button",
    { class: "btn", type: "submit" },
    "Iniciar sesión"
  );

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    field("Correo electrónico", email, { required: true }),
    field("Contraseña", password, { required: true }),
    errorBox,
    submit
  );

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    errorBox.replaceChildren();
    if (!email.value.trim() || !password.value) {
      errorBox.appendChild(alertBox("Indique el correo y la contraseña."));
      return;
    }
    submit.disabled = true;
    submit.textContent = "Verificando…";
    try {
      const payload = await api.login(email.value.trim(), password.value);
      onSuccess(payload);
    } catch (error) {
      const message =
        error instanceof ApiError
          ? error.message
          : "No se pudo iniciar sesión.";
      errorBox.appendChild(alertBox(message));
      password.value = "";
      password.focus();
    } finally {
      submit.disabled = false;
      submit.textContent = "Iniciar sesión";
    }
  });

  return el(
    "div",
    { class: "login-shell" },
    el(
      "div",
      { class: "login-card" },
      el(
        "div",
        { class: "login-card__brand" },
        el("span", { class: "login-card__mark", attrs: { "aria-hidden": "true" } }, "CT"),
        el(
          "div",
          {},
          el("strong", {}, "ContratoTech"),
          el("div", { class: "small muted" }, "Gestión de contratos de software")
        )
      ),
      el("h1", {}, "Iniciar sesión"),
      el("p", { class: "muted small" }, "Acceso local al entorno de trabajo."),
      el("div", { class: "stack" }, form),
      el(
        "p",
        { class: "login-card__foot" },
        "Solo se admiten conexiones desde localhost. La sesión expira por inactividad."
      )
    )
  );
}
