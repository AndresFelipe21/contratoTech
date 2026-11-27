/** Componentes reutilizables: avisos, modales, campos y estados. */

import { byId, clear, el, svg } from "./dom.js";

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

const ICONS = {
  file: [
    ["path", { d: "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" }],
    ["polyline", { points: "14 2 14 8 20 8" }],
  ],
  check: [["polyline", { points: "20 6 9 17 4 12" }]],
  shield: [["path", { d: "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" }]],
  clock: [
    ["circle", { cx: "12", cy: "12", r: "10" }],
    ["polyline", { points: "12 6 12 12 16 14" }],
  ],
  alert: [
    ["path", { d: "M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z" }],
    ["line", { x1: "12", y1: "9", x2: "12", y2: "13" }],
    ["line", { x1: "12", y1: "17", x2: "12.01", y2: "17" }],
  ],
  "credit-card": [
    ["rect", { x: "1", y: "4", width: "22", height: "16", rx: "2", ry: "2" }],
    ["line", { x1: "1", y1: "10", x2: "23", y2: "10" }],
  ],
  download: [
    ["path", { d: "M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" }],
    ["polyline", { points: "7 10 12 15 17 10" }],
    ["line", { x1: "12", y1: "15", x2: "12", y2: "3" }],
  ],
  printer: [
    ["polyline", { points: "6 9 6 2 18 2 18 9" }],
    ["path", { d: "M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2" }],
    ["rect", { x: "6", y: "14", width: "12", height: "8" }],
  ],
  plus: [
    ["line", { x1: "12", y1: "5", x2: "12", y2: "19" }],
    ["line", { x1: "5", y1: "12", x2: "19", y2: "12" }],
  ],
  wrench: [
    ["path", { d: "M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z" }],
  ],
  layers: [
    ["polygon", { points: "12 2 2 7 12 12 22 7 12 2" }],
    ["polyline", { points: "2 17 12 22 22 17" }],
    ["polyline", { points: "2 12 12 17 22 12" }],
  ],
};

export function svgIcon(name, size = 16) {
  const shapes = ICONS[name] || ICONS.file;
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg");
  svg.setAttribute("width", String(size));
  svg.setAttribute("height", String(size));
  svg.setAttribute("viewBox", "0 0 24 24");
  svg.setAttribute("fill", "none");
  svg.setAttribute("stroke", "currentColor");
  svg.setAttribute("stroke-width", "1.75");
  svg.setAttribute("stroke-linecap", "round");
  svg.setAttribute("stroke-linejoin", "round");
  svg.setAttribute("aria-hidden", "true");
  for (const [tag, attrs] of shapes) {
    const child = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) {
      child.setAttribute(k, v);
    }
    svg.appendChild(child);
  }
  return svg;
}

export function avatarInitials(name) {
  const parts = String(name || "").trim().split(/\s+/).filter(Boolean);
  if (!parts.length) {
    return "U";
  }
  if (parts.length === 1) {
    return parts[0].slice(0, 2).toUpperCase();
  }
  return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase();
}

export function progressBar(percent, { tone = "brand" } = {}) {
  const safe = Math.max(0, Math.min(100, Math.round(Number(percent) || 0)));
  return el("progress", {
    class: `progress ${tone === "ok" ? "progress--ok" : ""}`.trim(),
    max: "100",
    value: String(safe),
  });
}

export function kpiCard({ label, value, meta, icon = "file", progress = null, tone = "brand" }) {
  return el(
    "div",
    { class: "kpi-card" },
    el(
      "div",
      { class: "kpi-card__top" },
      el("span", { class: "kpi-card__label" }, label),
      el("span", { class: "kpi-card__icon" }, svgIcon(icon, 15))
    ),
    el("div", { class: "kpi-card__value" }, value),
    progress !== null ? progressBar(progress, { tone }) : null,
    meta ? el("div", { class: "kpi-card__meta" }, meta) : null
  );
}

export function emptyState(title, message, action = null, icon = "layers") {
  return el(
    "div",
    { class: "empty" },
    el("div", { class: "empty__icon" }, svgIcon(icon, 20)),
    el("div", { class: "empty__title" }, title),
    el("p", {}, message),
    action ? el("div", { class: "row" }, action) : null
  );
}

export function alertBox(message, kind = "error") {
  const iconName = kind === "info" ? "clock" : "alert";
  return el(
    "div",
    { class: `alert alert--${kind}`, attrs: { role: kind === "error" ? "alert" : "status" } },
    el("span", { class: "alert__icon" }, svgIcon(iconName, 16)),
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

const ICON_SHAPES = {
  mail: [
    { tag: "rect", attrs: { x: 3, y: 5, width: 18, height: 14, rx: 2 } },
    { tag: "path", attrs: { d: "m3 7 9 6 9-6" } },
  ],
  lock: [
    { tag: "rect", attrs: { x: 4, y: 11, width: 16, height: 10, rx: 2 } },
    { tag: "path", attrs: { d: "M8 11V7a4 4 0 0 1 8 0v4" } },
  ],
  user: [
    { tag: "circle", attrs: { cx: 12, cy: 8, r: 4 } },
    { tag: "path", attrs: { d: "M5 20a7 7 0 0 1 14 0" } },
  ],
  eye: [
    { tag: "path", attrs: { d: "M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z" } },
    { tag: "circle", attrs: { cx: 12, cy: 12, r: 3 } },
  ],
  "eye-off": [
    { tag: "path", attrs: { d: "M9.88 9.88a3 3 0 1 0 4.24 4.24" } },
    { tag: "path", attrs: { d: "M10.73 5.08A10.43 10.43 0 0 1 12 5c6.5 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68" } },
    { tag: "path", attrs: { d: "M6.61 6.61A13.53 13.53 0 0 0 2 12s3.5 7 10 7a9.74 9.74 0 0 0 5.39-1.61" } },
    { tag: "line", attrs: { x1: 2, y1: 2, x2: 22, y2: 22 } },
  ],
  check: [
    { tag: "path", attrs: { d: "M20 6 9 17l-5-5" } },
  ],
  shield: [
    { tag: "path", attrs: { d: "M12 3 4 6.5v5.5c0 5 3.5 8.5 8 10 4.5-1.5 8-5 8-10V6.5L12 3Z" } },
    { tag: "path", attrs: { d: "m9 12 2 2 4-4" } },
  ],
  briefcase: [
    { tag: "rect", attrs: { x: 3, y: 7, width: 18, height: 13, rx: 2 } },
    { tag: "path", attrs: { d: "M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2" } },
    { tag: "path", attrs: { d: "M3 12h18" } },
  ],
  code: [
    { tag: "path", attrs: { d: "m8 8-4 4 4 4" } },
    { tag: "path", attrs: { d: "m16 8 4 4-4 4" } },
    { tag: "path", attrs: { d: "m13 6-2 12" } },
  ],
  "file-text": [
    { tag: "path", attrs: { d: "M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z" } },
    { tag: "path", attrs: { d: "M14 2v6h6" } },
    { tag: "path", attrs: { d: "M8 13h8" } },
    { tag: "path", attrs: { d: "M8 17h5" } },
  ],
  "arrow-right": [
    { tag: "path", attrs: { d: "M5 12h14" } },
    { tag: "path", attrs: { d: "m13 6 6 6-6 6" } },
  ],
};

export function icon(name, { size = 16, className = "" } = {}) {
  const shapes = ICON_SHAPES[name] || [];
  return svg("0 0 24 24", shapes, {
    width: size,
    height: size,
    class: `icon ${className}`.trim(),
    stroke: "currentColor",
    strokeWidth: 1.85,
    strokeLinecap: "round",
    strokeLinejoin: "round",
  });
}

export function inputGroup(control, { leading = null, trailing = null } = {}) {
  return el(
    "div",
    { class: `input-group${leading ? " has-leading" : ""}${trailing ? " has-trailing" : ""}` },
    leading ? el("span", { class: "input-group__leading", attrs: { "aria-hidden": "true" } }, leading) : null,
    control,
    trailing ? el("div", { class: "input-group__trailing" }, trailing) : null
  );
}

export function segmentedControl({ options, value, onChange, ariaLabel }) {
  let current = value;
  const buttons = new Map();

  const sync = () => {
    for (const [val, btn] of buttons.entries()) {
      const active = val === current;
      btn.classList.toggle("is-active", active);
      btn.setAttribute("aria-selected", active ? "true" : "false");
    }
  };

  const container = el(
    "div",
    { class: "segmented", attrs: { role: "tablist", "aria-label": ariaLabel } },
    ...options.map((opt) => {
      const btn = el(
        "button",
        {
          class: "segmented__btn",
          type: "button",
          attrs: { role: "tab", "aria-selected": opt.value === current ? "true" : "false" },
          onClick: () => {
            if (current === opt.value) {
              return;
            }
            current = opt.value;
            sync();
            onChange(current);
          },
        },
        opt.label
      );
      buttons.set(opt.value, btn);
      return btn;
    })
  );

  sync();
  return {
    element: container,
    setValue(nextValue) {
      current = nextValue;
      sync();
    },
  };
}

export function roleSelector({ name, options, value, onChange }) {
  let current = value;
  const cards = new Map();
  const radios = new Map();

  const sync = () => {
    for (const [val, card] of cards.entries()) {
      const active = val === current;
      card.classList.toggle("is-selected", active);
      const radio = radios.get(val);
      if (radio) {
        radio.checked = active;
      }
    }
  };

  const container = el(
    "div",
    { class: "role-cards", attrs: { role: "radiogroup" } },
    ...options.map((opt) => {
      const radio = el("input", {
        class: "role-card__radio",
        type: "radio",
        name,
        value: opt.value,
        checked: opt.value === current,
        onChange: () => {
          current = opt.value;
          sync();
          if (onChange) {
            onChange(current);
          }
        },
      });
      const card = el(
        "label",
        { class: "role-card" },
        radio,
        el(
          "div",
          { class: "role-card__head" },
          el("span", { class: "role-card__icon", attrs: { "aria-hidden": "true" } }, icon(opt.icon, { size: 16 })),
          el("span", { class: "role-card__code mono" }, opt.code),
          el("span", { class: "role-card__check", attrs: { "aria-hidden": "true" } }, icon("check", { size: 13 }))
        ),
        el("div", { class: "role-card__title" }, opt.label),
        el("div", { class: "role-card__desc" }, opt.description)
      );
      cards.set(opt.value, card);
      radios.set(opt.value, radio);
      return card;
    })
  );

  sync();
  return {
    element: container,
    getValue: () => current,
    setValue(nextValue) {
      current = nextValue;
      sync();
    },
  };
}
