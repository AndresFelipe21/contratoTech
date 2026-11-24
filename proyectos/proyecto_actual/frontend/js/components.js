/** Componentes reutilizables: avisos, modales, campos y estados. */

import { byId, clear, el } from "./dom.js";

let modalCounter = 0;
let activeModal = null;

export function toast(message, kind = "success") {
  const container = byId("toasts");
  if (!container) {
    return;
  }
  const node = el(
    "div",
    { class: `toast toast--${kind}`, attrs: { role: "status" } },
    message
  );
  container.appendChild(node);
  window.setTimeout(() => {
    node.remove();
  }, 5200);
}

export function field(labelText, control, { hint, required = false } = {}) {
  const id = control.id || `field-${Math.random().toString(36).slice(2, 9)}`;
  control.id = id;
  return el(
    "div",
    { class: "field" },
    el(
      "label",
      { class: "field__label", attrs: { for: id } },
      labelText,
      required ? el("span", { class: "req", attrs: { "aria-hidden": "true" } }, "*") : null
    ),
    control,
    hint ? el("span", { class: "field__hint" }, hint) : null
  );
}

export function checkbox(labelText, input, { hint } = {}) {
  const id = input.id || `check-${Math.random().toString(36).slice(2, 9)}`;
  input.id = id;
  return el(
    "div",
    { class: "field" },
    el(
      "label",
      { class: "checkbox", attrs: { for: id } },
      input,
      el("span", {}, labelText)
    ),
    hint ? el("span", { class: "field__hint" }, hint) : null
  );
}

export function statusBadge(kind, label) {
  const safeKind = String(kind || "neutral").replace(/[^a-z-]/g, "");
  return el("span", { class: `badge badge--${safeKind || "neutral"}` }, label);
}

export function loading(message = "Cargando…") {
  return el(
    "div",
    { class: "loading", attrs: { role: "status" } },
    el("div", { class: "spinner", attrs: { "aria-hidden": "true" } }),
    message
  );
}

export function emptyState(title, message, action = null) {
  return el(
    "div",
    { class: "empty" },
    el("div", { class: "empty__title" }, title),
    el("p", {}, message),
    action ? el("div", { class: "row" }, action) : null
  );
}

export function alertBox(message, kind = "error") {
  return el(
    "div",
    { class: `alert alert--${kind}`, attrs: { role: kind === "error" ? "alert" : "status" } },
    el("span", {}, message)
  );
}

export function pagination({ total, limit, offset, onChange }) {
  const from = total === 0 ? 0 : offset + 1;
  const to = Math.min(offset + limit, total);
  return el(
    "div",
    { class: "pagination" },
    el("span", {}, `${from}–${to} de ${total}`),
    el(
      "button",
      {
        class: "btn btn--secondary btn--small",
        type: "button",
        disabled: offset <= 0,
        onClick: () => onChange(Math.max(0, offset - limit)),
      },
      "Anterior"
    ),
    el(
      "button",
      {
        class: "btn btn--secondary btn--small",
        type: "button",
        disabled: to >= total,
        onClick: () => onChange(offset + limit),
      },
      "Siguiente"
    )
  );
}

export function openModal({ title, body, actions = [], wide = false, onClose }) {
  closeModal();
  const root = byId("modal-root");
  const titleId = `modal-title-${++modalCounter}`;
  const previousFocus = document.activeElement;

  const close = () => {
    if (!activeModal) {
      return;
    }
    document.removeEventListener("keydown", activeModal.onKeyDown);
    clear(root);
    activeModal = null;
    if (onClose) {
      onClose();
    }
    if (previousFocus && typeof previousFocus.focus === "function") {
      previousFocus.focus();
    }
  };

  const footer = actions.length
    ? el(
        "div",
        { class: "modal__foot" },
        ...actions.map((action) =>
          el(
            "button",
            {
              class: `btn ${action.variant ? `btn--${action.variant}` : ""}`.trim(),
              type: "button",
              disabled: Boolean(action.disabled),
              onClick: () => action.onClick(close),
            },
            action.label
          )
        )
      )
    : null;

  const dialog = el(
    "div",
    {
      class: `modal${wide ? " modal--wide" : ""}`,
      attrs: { role: "dialog", "aria-modal": "true", "aria-labelledby": titleId },
    },
    el(
      "div",
      { class: "modal__head" },
      el("h2", { class: "modal__title", id: titleId }, title),
      el(
        "button",
        {
          class: "modal__close",
          type: "button",
          attrs: { "aria-label": "Cerrar" },
          onClick: close,
        },
        "×"
      )
    ),
    el("div", { class: "modal__body" }, body),
    footer
  );

  const backdrop = el(
    "div",
    {
      class: "modal-backdrop",
      onClick: (event) => {
        if (event.target === backdrop) {
          close();
        }
      },
    },
    dialog
  );

  const onKeyDown = (event) => {
    if (event.key === "Escape") {
      close();
    }
  };

  activeModal = { close, onKeyDown };
  root.appendChild(backdrop);
  document.addEventListener("keydown", onKeyDown);

  const focusable = dialog.querySelector(
    "input, select, textarea, button, [href], [tabindex]:not([tabindex='-1'])"
  );
  if (focusable) {
    focusable.focus();
  }
  return { close };
}

export function closeModal() {
  if (activeModal) {
    activeModal.close();
  }
}

export function confirmDialog({ title, message, confirmLabel = "Confirmar", danger = false }) {
  return new Promise((resolve) => {
    let settled = false;
    const finish = (value) => {
      if (!settled) {
        settled = true;
        resolve(value);
      }
    };
    openModal({
      title,
      body: el("p", {}, message),
      actions: [
        {
          label: "Cancelar",
          variant: "secondary",
          onClick: (close) => {
            finish(false);
            close();
          },
        },
        {
          label: confirmLabel,
          variant: danger ? "danger" : undefined,
          onClick: (close) => {
            finish(true);
            close();
          },
        },
      ],
      onClose: () => finish(false),
    });
  });
}
