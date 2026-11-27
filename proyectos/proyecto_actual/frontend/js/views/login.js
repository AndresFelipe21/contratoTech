/** Vista de inicio de sesion y registro local. */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  field,
  icon,
  inputGroup,
  openModal,
  roleSelector,
  segmentedControl,
  statusBadge,
} from "../components.js";
import { el, svg } from "../dom.js";

function brandLogo() {
  return svg(
    "0 0 64 64",
    [
      { tag: "rect", attrs: { width: 64, height: 64, rx: 14, fill: "#134e5e" } },
      {
        tag: "path",
        attrs: {
          d: "M18 16h22l8 8v24a4 4 0 0 1-4 4H18a4 4 0 0 1-4-4V20a4 4 0 0 1 4-4Z",
          fill: "#f4f7f6",
        },
      },
      { tag: "path", attrs: { d: "M40 16v10h10", fill: "#b8d2ce" } },
      {
        tag: "path",
        attrs: {
          d: "M22 34h18M22 40h18M22 46h11",
          stroke: "#134e5e",
          "stroke-width": 3,
          "stroke-linecap": "round",
        },
      },
    ],
    { width: 38, height: 38, class: "login-brand__svg" }
  );
}

function buildShowcase() {
  const checklist = [
    "Cláusulas de propiedad intelectual y alcance",
    "Entregables ligados a criterios de aceptación",
    "Trazabilidad de versiones, pagos y garantías",
  ];

  const dossier = el(
    "div",
    { class: "dossier-preview", attrs: { "aria-hidden": "true" } },
    el(
      "div",
      { class: "dossier-preview__head" },
      el(
        "div",
        { class: "dossier-preview__id" },
        el("span", { class: "dossier-preview__label" }, "EXPEDIENTE"),
        el("strong", { class: "mono" }, "CT-2026-014")
      ),
      statusBadge("active", "Vigente")
    ),
    el(
      "div",
      { class: "dossier-preview__title" },
      "Plataforma de facturación y conciliación"
    ),
    el(
      "div",
      { class: "dossier-preview__parties" },
      el("span", { class: "dossier-pill" }, "Cliente (AC-02)"),
      el("span", { class: "dossier-preview__arrow" }, "↔"),
      el("span", { class: "dossier-pill" }, "Desarrollador (AC-03)")
    ),
    el(
      "div",
      { class: "dossier-preview__progress" },
      el(
        "div",
        { class: "dossier-preview__progress-head" },
        el("span", {}, "Avance de entregables"),
        el("strong", { class: "mono" }, "3 / 4")
      ),
      el(
        "div",
        { class: "progress-bar progress-bar--dark" },
        el("div", { class: "progress-bar__fill progress-bar__fill--75" })
      )
    ),
    el(
      "ul",
      { class: "dossier-preview__list" },
      ...checklist.map((item) =>
        el(
          "li",
          {},
          el("span", { class: "dossier-preview__check" }, icon("check", { size: 12 })),
          el("span", {}, item)
        )
      )
    ),
    el("div", { class: "dossier-preview__caption" }, "Vista ilustrativa del flujo contractual")
  );

  return el(
    "aside",
    { class: "login-showcase", attrs: { "aria-label": "Resumen de la plataforma" } },
    el(
      "div",
      { class: "login-showcase__top" },
      el(
        "div",
        { class: "login-brand" },
        brandLogo(),
        el(
          "div",
          {},
          el("div", { class: "login-brand__name" }, "ContratoTech"),
          el("div", { class: "login-brand__sub" }, "Gestión contractual de software")
        )
      ),
      el(
        "div",
        { class: "login-showcase__copy" },
        el("h2", {}, "Control técnico y respaldo legal en cada entrega."),
        el(
          "p",
          {},
          "Centraliza versiones contractuales, criterios de aceptación, evidencia de entregas y garantías entre cliente y desarrollador."
        )
      ),
      dossier
    ),
    el(
      "div",
      { class: "login-showcase__foot" },
      el("span", { class: "login-showcase__norm" }, icon("shield", { size: 14 }), "Ley 1581 de 2012 · Ley 527 de 1999"),
      el("span", { class: "mono" }, "v0.1 · Local")
    )
  );
}

function openLegalSummaryModal() {
  const image = el("img", {
    class: "legal-infographic",
    src: "/assets/resumen-leyes.jpg",
    alt: "Infografía del Marco Legal de ContratoTech: Ley 1581 de 2012 y Circular SIC 002/2024, Ley 527 de 1999 y Decreto 2364/2012, Ley 1480 de 2011 y Ley 2439/2024, Ley 23 de 1982, Decisiones Andinas 351 y 486, Ley 1915/2018 y Ley 1273 de 2009.",
  });

  const body = el(
    "div",
    { class: "stack" },
    el("div", { class: "legal-infographic-wrap" }, image),
    el(
      "p",
      { class: "small muted" },
      "Resumen de las normas principales que respaldan la plataforma. ContratoTech es una herramienta de gestión contractual: no intermedia dinero ni realiza reportes financieros (Ley 1328/2009, Ley 1266/2008)."
    )
  );

  openModal({
    title: "Marco legal de ContratoTech",
    wide: true,
    body,
    actions: [
      {
        label: "Cerrar",
        onClick: (close) => close(),
      },
    ],
  });
}

async function openTermsModal(checkbox) {
  let accepted = false;
  let notices = {};
  try {
    const payload = await api.legalNotices();
    notices = payload.notices || {};
  } catch {
    notices = {};
  }

  const sections = Object.entries(notices)
    .filter(([, value]) => value && typeof value === "object" && value.title)
    .map(([, item]) =>
      el(
        "div",
        { class: "section-block" },
        el("h3", { class: "card__title" }, item.title),
        el("p", { class: "small" }, item.summary),
        item.ai_and_sensitive_data
          ? el("p", { class: "small muted" }, item.ai_and_sensitive_data)
          : null,
        el("p", { class: "small muted" }, `Normas: ${(item.norms || []).join(" · ")}`)
      )
    );

  const body = el(
    "div",
    { class: "stack" },
    el(
      "p",
      { class: "small" },
      `Versión de la política: ${notices.policy_version || "2026.11"}. Lea los términos y condiciones aplicables al tratamiento de datos personales, comercio electrónico, firma electrónica y propiedad intelectual:`
    ),
    ...(sections.length
      ? sections
      : [
          el(
            "p",
            { class: "small" },
            "Sus datos personales serán tratados conforme a la Ley 1581 de 2012, el Decreto 1377 de 2013 y la Circular Externa 002 de 2024 de la SIC exclusivamente para la gestión contractual, evidencia digital y atención de PQRS."
          ),
        ])
  );

  openModal({
    title: "Términos, Condiciones y Política de Tratamiento de Datos",
    wide: true,
    body,
    onClose: () => {
      if (!accepted) {
        checkbox.checked = false;
      }
    },
    actions: [
      {
        label: "No aceptar",
        variant: "secondary",
        onClick: (close) => {
          accepted = false;
          checkbox.checked = false;
          close();
        },
      },
      {
        label: "Aceptar términos y condiciones",
        onClick: (close) => {
          accepted = true;
          checkbox.checked = true;
          close();
        },
      },
    ],
  });
}

export function renderLogin({ onSuccess }) {
  let mode = "login";
  let passwordVisible = false;

  const title = el("h1", { class: "login-panel__title" }, "Iniciar sesión");
  const subtitle = el(
    "p",
    { class: "login-panel__subtitle" },
    "Ingresa con tus credenciales para acceder a tus expedientes."
  );
  const errorBox = el("div", { class: "login-panel__error" });

  const displayName = el("input", {
    class: "input",
    type: "text",
    name: "display_name",
    placeholder: "Ej. Laura Méndez",
    attrs: { autocomplete: "name", minlength: 2, maxlength: 120 },
  });
  const displayNameField = field(
    "Nombre completo",
    inputGroup(displayName, { leading: icon("user", { size: 16 }) }),
    { required: true }
  );

  const rolePicker = roleSelector({
    name: "role",
    value: "AC-02",
    options: [
      {
        value: "AC-02",
        code: "AC-02",
        icon: "briefcase",
        label: "Cliente",
        description: "Contrata software, aprueba entregas y gestiona garantías.",
      },
      {
        value: "AC-03",
        code: "AC-03",
        icon: "code",
        label: "Desarrollador",
        description: "Ejecuta hitos, registra entregas y documenta soporte.",
      },
    ],
  });
  const roleField = el(
    "div",
    { class: "field" },
    el(
      "span",
      { class: "field__label" },
      "Tipo de cuenta",
      el("span", { class: "req", attrs: { "aria-hidden": "true" } }, "*")
    ),
    rolePicker.element
  );

  const email = el("input", {
    class: "input",
    type: "email",
    name: "email",
    placeholder: "nombre@empresa.com",
    attrs: { autocomplete: "username", required: true, autofocus: true },
  });
  const emailField = field(
    "Correo electrónico",
    inputGroup(email, { leading: icon("mail", { size: 16 }) }),
    { required: true }
  );

  const password = el("input", {
    class: "input",
    type: "password",
    name: "password",
    placeholder: "••••••••",
    attrs: { autocomplete: "current-password", required: true },
  });

  const togglePasswordBtn = el(
    "button",
    {
      class: "input-action",
      type: "button",
      attrs: { "aria-label": "Mostrar contraseña", "aria-pressed": "false" },
      onClick: () => {
        passwordVisible = !passwordVisible;
        password.type = passwordVisible ? "text" : "password";
        togglePasswordBtn.setAttribute(
          "aria-label",
          passwordVisible ? "Ocultar contraseña" : "Mostrar contraseña"
        );
        togglePasswordBtn.setAttribute("aria-pressed", passwordVisible ? "true" : "false");
        togglePasswordBtn.replaceChildren(
          icon(passwordVisible ? "eye-off" : "eye", { size: 16 })
        );
      },
    },
    icon("eye", { size: 16 })
  );

  const passwordField = field(
    "Contraseña",
    inputGroup(password, {
      leading: icon("lock", { size: 16 }),
      trailing: togglePasswordBtn,
    }),
    { required: true }
  );

  const meterBar = el("div", { class: "password-meter__fill" });
  const meterText = el("span", { class: "password-meter__text" }, "Mínimo 6 caracteres");
  const passwordHint = el(
    "div",
    { class: "password-meter" },
    el("div", { class: "password-meter__track" }, meterBar),
    meterText
  );

  function updatePasswordMeter() {
    const len = password.value.length;
    const valid = len >= 6;
    passwordHint.classList.toggle("is-valid", valid);
    passwordHint.classList.toggle("is-partial", len > 0 && !valid);
    meterText.textContent = valid
      ? "Longitud mínima cumplida (6+ caracteres)"
      : "Mínimo 6 caracteres";
  }
  password.addEventListener("input", updatePasswordMeter);

  const privacyCheckbox = el("input", {
    type: "checkbox",
    name: "privacy_accepted",
  });
  privacyCheckbox.addEventListener("change", () => {
    if (privacyCheckbox.checked) {
      openTermsModal(privacyCheckbox);
    }
  });
  const readTermsBtn = el(
    "button",
    {
      class: "btn btn--link small",
      type: "button",
      onClick: () => openTermsModal(privacyCheckbox),
    },
    "Consultar política y términos"
  );
  const privacyField = el(
    "div",
    { class: "consent-box" },
    el(
      "label",
      { class: "checkbox" },
      privacyCheckbox,
      el(
        "span",
        { class: "small" },
        "Autorizo el tratamiento de mis datos personales y acepto los términos y condiciones (Ley 1581 de 2012)."
      )
    ),
    el("div", { class: "consent-box__action" }, readTermsBtn)
  );

  const submitLabel = el("span", {}, "Iniciar sesión");
  const submit = el(
    "button",
    { class: "btn btn--block btn--lg", type: "submit" },
    submitLabel,
    icon("arrow-right", { size: 16 })
  );

  const modeSwitcher = segmentedControl({
    ariaLabel: "Modo de acceso",
    value: mode,
    options: [
      { value: "login", label: "Iniciar sesión" },
      { value: "register", label: "Crear cuenta" },
    ],
    onChange: (nextMode) => {
      mode = nextMode;
      syncMode();
    },
  });

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    displayNameField,
    roleField,
    emailField,
    passwordField,
    passwordHint,
    privacyField,
    errorBox,
    submit
  );

  function syncMode() {
    const isRegister = mode === "register";
    displayNameField.hidden = !isRegister;
    roleField.hidden = !isRegister;
    passwordHint.hidden = !isRegister;
    privacyField.hidden = !isRegister;
    displayName.required = isRegister;
    password.setAttribute(
      "autocomplete",
      isRegister ? "new-password" : "current-password"
    );
    title.textContent = isRegister ? "Crear cuenta" : "Iniciar sesión";
    subtitle.textContent = isRegister
      ? "Regístrate como cliente o desarrollador en el entorno local."
      : "Ingresa con tus credenciales para acceder a tus expedientes.";
    submitLabel.textContent = isRegister ? "Crear cuenta" : "Iniciar sesión";
    modeSwitcher.setValue(mode);
    errorBox.replaceChildren();
    if (isRegister) {
      updatePasswordMeter();
    }
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    errorBox.replaceChildren();

    const cleanEmail = email.value.trim();
    const cleanName = displayName.value.trim();
    const rawPassword = password.value;

    if (mode === "register") {
      if (!cleanName || !cleanEmail || !rawPassword) {
        errorBox.appendChild(
          alertBox("Complete nombre, correo electrónico y contraseña.")
        );
        return;
      }
      if (rawPassword.length < 6) {
        errorBox.appendChild(
          alertBox("La contraseña debe tener al menos 6 caracteres.")
        );
        return;
      }
      if (!privacyCheckbox.checked) {
        errorBox.appendChild(
          alertBox(
            "Debe autorizar el tratamiento de datos personales para registrarse (Ley 1581 de 2012)."
          )
        );
        return;
      }
    } else if (!cleanEmail || !rawPassword) {
      errorBox.appendChild(alertBox("Indique el correo y la contraseña."));
      return;
    }

    submit.disabled = true;
    submitLabel.textContent = mode === "register" ? "Registrando…" : "Verificando…";
    try {
      const payload =
        mode === "register"
          ? await api.register({
              display_name: cleanName,
              email: cleanEmail,
              role: rolePicker.getValue(),
              password: rawPassword,
              privacy_accepted: true,
            })
          : await api.login(cleanEmail, rawPassword);
      onSuccess(payload);
    } catch (error) {
      const fallback =
        mode === "register"
          ? "No se pudo completar el registro."
          : "No se pudo iniciar sesión.";
      const message = error instanceof ApiError ? error.message : fallback;
      errorBox.appendChild(alertBox(message));
      password.value = "";
      updatePasswordMeter();
      password.focus();
    } finally {
      submit.disabled = false;
      submitLabel.textContent = mode === "register" ? "Crear cuenta" : "Iniciar sesión";
    }
  });

  syncMode();

  const panel = el(
    "section",
    { class: "login-panel", attrs: { "aria-label": "Acceso a la cuenta" } },
    el(
      "div",
      { class: "login-panel__mobile-brand" },
      brandLogo(),
      el(
        "div",
        {},
        el("strong", {}, "ContratoTech"),
        el("div", { class: "small muted" }, "Gestión de contratos de software")
      )
    ),
    el(
      "div",
      { class: "login-panel__head" },
      modeSwitcher.element,
      title,
      subtitle
    ),
    form
  );

  const legalSummaryBtn = el(
    "button",
    {
      class: "btn btn--secondary login-legal-btn",
      type: "button",
      attrs: {
        "aria-label": "Resumen de leyes",
        title: "Resumen de leyes",
      },
      onClick: openLegalSummaryModal,
    },
    icon("shield", { size: 18 })
  );

  return el(
    "div",
    { class: "login-shell" },
    legalSummaryBtn,
    el("div", { class: "login-layout" }, buildShowcase(), panel)
  );
}
