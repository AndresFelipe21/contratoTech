/** Editores compuestos reutilizados por contratos y entregables. */

import { el } from "./dom.js";
import { checkbox, field } from "./components.js";

function iconButton(label, onClick, extraClass = "") {
  return el(
    "button",
    {
      class: `btn btn--secondary btn--small ${extraClass}`.trim(),
      type: "button",
      onClick,
      attrs: { "aria-label": label },
    },
    label
  );
}

export function sectionsEditor(initialSections = []) {
  const list = el("div", { class: "stack" });
  const rows = [];

  const addRow = (section = { key: "", text: "" }) => {
    const keyInput = el("input", {
      class: "input",
      type: "text",
      value: section.key || "",
      placeholder: "objeto",
      attrs: { maxlength: "80", "aria-label": "Clave de la sección" },
    });
    const textInput = el("textarea", {
      class: "textarea",
      value: section.text || "",
      placeholder: "Texto de la sección…",
      attrs: { rows: "4", "aria-label": "Texto de la sección" },
    });
    const row = el(
      "div",
      { class: "section-block" },
      el(
        "div",
        { class: "row row--between" },
        el("span", { class: "section-block__key" }, "Sección"),
        iconButton("Quitar", () => {
          if (rows.length <= 1) {
            keyInput.value = "";
            textInput.value = "";
            return;
          }
          const index = rows.indexOf(entry);
          rows.splice(index, 1);
          row.remove();
        })
      ),
      el(
        "div",
        { class: "form-grid" },
        field("Clave", keyInput, { hint: "Identificador corto, por ejemplo «objeto»." }),
        field("Texto", textInput)
      )
    );
    const entry = { row, keyInput, textInput };
    rows.push(entry);
    list.appendChild(row);
  };

  const initial = Array.isArray(initialSections) && initialSections.length
    ? initialSections
    : [{ key: "", text: "" }];
  initial.forEach((section) => addRow(section));

  const node = el(
    "div",
    { class: "stack" },
    list,
    el(
      "div",
      { class: "row" },
      iconButton("Añadir sección", () => addRow())
    )
  );

  const read = () =>
    rows
      .map(({ keyInput, textInput }) => ({
        key: keyInput.value.trim(),
        text: textInput.value.trim(),
      }))
      .filter((section) => section.key || section.text);

  return { node, read };
}

export function sectionsFromContent(content) {
  if (content && Array.isArray(content.sections)) {
    return content.sections
      .filter((section) => section && typeof section === "object")
      .map((section) => ({
        key: String(section.key ?? ""),
        text: String(section.text ?? ""),
      }));
  }
  return [];
}

const CLAUSE_TYPE_OPTIONS = [
  ["clause", "Cláusula"],
  ["condition", "Condición"],
];

function legacySectionTitle(key) {
  const text = String(key ?? "").replace(/_/g, " ").trim();
  if (!text) {
    return "Cláusula";
  }
  return text.charAt(0).toUpperCase() + text.slice(1);
}

/** Normaliza `content.clauses` y convierte secciones heredadas a cláusulas. */
export function clausesFromContent(content) {
  if (content && Array.isArray(content.clauses)) {
    return content.clauses
      .filter((clause) => clause && typeof clause === "object")
      .map((clause) => ({
        key: clause.key ? String(clause.key) : "",
        type: clause.type === "condition" ? "condition" : "clause",
        title: String(clause.title ?? ""),
        text: String(clause.text ?? ""),
        required: clause.required === true,
      }));
  }
  return sectionsFromContent(content).map((section) => ({
    key: section.key,
    type: "clause",
    title: legacySectionTitle(section.key),
    text: section.text,
    required: false,
  }));
}

export function clausesEditor(initialClauses = []) {
  const list = el("div", { class: "stack" });
  const rows = [];

  const reorder = (from, to) => {
    if (to < 0 || to >= rows.length) {
      return;
    }
    const [entry] = rows.splice(from, 1);
    rows.splice(to, 0, entry);
    rows.forEach((item) => list.appendChild(item.row));
  };

  const addRow = (clause = {}) => {
    const keyInput = el("input", {
      class: "input",
      type: "text",
      value: clause.key || "",
      placeholder: "objeto",
      attrs: { maxlength: "80", "aria-label": "Clave de la cláusula" },
    });
    const typeInput = el(
      "select",
      { class: "select", attrs: { "aria-label": "Tipo de cláusula" } },
      ...CLAUSE_TYPE_OPTIONS.map(([value, label]) =>
        el("option", { value, selected: (clause.type || "clause") === value }, label)
      )
    );
    const titleInput = el("input", {
      class: "input",
      type: "text",
      value: clause.title || "",
      placeholder: "Título de la cláusula",
      attrs: { maxlength: "200", "aria-label": "Título de la cláusula" },
    });
    const textInput = el("textarea", {
      class: "textarea",
      value: clause.text || "",
      placeholder: "Texto de la cláusula…",
      attrs: { rows: "4", maxlength: "5000", "aria-label": "Texto de la cláusula" },
    });
    const requiredInput = el("input", {
      type: "checkbox",
      checked: clause.required === true,
    });
    const textField = field("Texto", textInput);
    textField.classList.add("field--full");

    const row = el(
      "div",
      { class: "section-block" },
      el(
        "div",
        { class: "row row--between" },
        el("span", { class: "section-block__key" }, "Cláusula o condición"),
        el(
          "div",
          { class: "row" },
          iconButton("Subir", () => {
            const index = rows.indexOf(entry);
            reorder(index, index - 1);
          }),
          iconButton("Bajar", () => {
            const index = rows.indexOf(entry);
            reorder(index, index + 1);
          }),
          iconButton("Quitar", () => {
            if (rows.length <= 1) {
              keyInput.value = "";
              titleInput.value = "";
              textInput.value = "";
              requiredInput.checked = false;
              return;
            }
            const index = rows.indexOf(entry);
            rows.splice(index, 1);
            row.remove();
          })
        )
      ),
      el(
        "div",
        { class: "form-grid" },
        field("Clave (opcional)", keyInput, {
          hint: "Minúsculas, dígitos o guion bajo. Enlaza con el catálogo.",
        }),
        field("Tipo", typeInput, { required: true }),
        field("Título", titleInput, { required: true }),
        textField
      ),
      checkbox("Obligatoria", requiredInput, {
        hint: "Marca la cláusula como exigible dentro del contrato.",
      })
    );
    const entry = { row, keyInput, typeInput, titleInput, textInput, requiredInput };
    rows.push(entry);
    list.appendChild(row);
  };

  const initial = Array.isArray(initialClauses) && initialClauses.length
    ? initialClauses
    : [{}];
  initial.forEach((clause) => addRow(clause));

  const node = el(
    "div",
    { class: "stack" },
    list,
    el(
      "div",
      { class: "row" },
      iconButton("Añadir cláusula o condición", () => addRow())
    )
  );

  const read = () =>
    rows
      .map(({ keyInput, typeInput, titleInput, textInput, requiredInput }) => {
        const clause = {
          type: typeInput.value,
          title: titleInput.value.trim(),
          text: textInput.value.trim(),
          required: requiredInput.checked,
        };
        const key = keyInput.value.trim();
        if (key) {
          clause.key = key;
        }
        return clause;
      })
      .filter((clause) => clause.key || clause.title || clause.text);

  return { node, read };
}

function partyCard(party, onRemove) {
  const type = el(
    "select",
    { class: "select", attrs: { "aria-label": "Tipo de parte" } },
    el("option", { value: "client", selected: party.party_type === "client" }, "Cliente"),
    el("option", { value: "developer", selected: party.party_type === "developer" }, "Desarrollador")
  );
  const legalName = el("input", {
    class: "input",
    type: "text",
    value: party.legal_name || "",
    attrs: { maxlength: "200", autocomplete: "organization" },
  });
  const taxId = el("input", {
    class: "input",
    type: "text",
    value: party.tax_id || "",
    attrs: { maxlength: "40" },
  });
  const representative = el("input", {
    class: "input",
    type: "text",
    value: party.representative || "",
    attrs: { maxlength: "200" },
  });
  const email = el("input", {
    class: "input",
    type: "email",
    value: party.email || "",
    attrs: { maxlength: "254", autocomplete: "email" },
  });

  const node = el(
    "fieldset",
    { class: "fieldset" },
    el("legend", { class: "fieldset__legend" }, "Parte del contrato"),
    el(
      "div",
      { class: "form-grid" },
      field("Tipo", type, { required: true }),
      field("Razón social", legalName, { required: true }),
      field("Identificación fiscal", taxId),
      field("Representante", representative, { required: true }),
      field("Correo de contacto", email, { required: true }),
      el(
        "div",
        { class: "field field--full" },
        el(
          "div",
          { class: "row" },
          iconButton("Quitar parte", () => onRemove(node))
        )
      )
    )
  );

  return {
    node,
    read: () => ({
      party_type: type.value,
      legal_name: legalName.value.trim(),
      tax_id: taxId.value.trim() || null,
      representative: representative.value.trim(),
      email: email.value.trim(),
      user_id: party.user_id || null,
    }),
  };
}

export function partiesEditor(initialParties = []) {
  const list = el("div", { class: "stack" });
  const cards = [];

  const addParty = (party = { party_type: "client" }) => {
    const card = partyCard(party, (node) => {
      if (cards.length <= 2) {
        return;
      }
      const index = cards.findIndex((item) => item.node === node);
      if (index >= 0) {
        cards.splice(index, 1);
        node.remove();
      }
    });
    cards.push(card);
    list.appendChild(card.node);
  };

  const initial = Array.isArray(initialParties) && initialParties.length
    ? initialParties
    : [
        { party_type: "client" },
        { party_type: "developer" },
      ];
  initial.forEach((party) => addParty(party));

  const node = el(
    "div",
    { class: "stack" },
    list,
    el(
      "div",
      { class: "row" },
      iconButton("Añadir otra parte", () => addParty({ party_type: "client" }))
    ),
    el(
      "span",
      { class: "field__hint" },
      "Se exige al menos una parte cliente y una desarrolladora, sin duplicados del mismo tipo y razón social."
    )
  );

  const read = () => cards.map((card) => card.read());
  return { node, read };
}

export function criteriaEditor(initialCriteria = []) {
  const list = el("div", { class: "stack" });
  const inputs = [];

  const addRow = (value = "") => {
    const input = el("input", {
      class: "input",
      type: "text",
      value,
      placeholder: "Condición observable y método de verificación",
      attrs: { maxlength: "500" },
    });
    const row = el(
      "div",
      { class: "row" },
      input,
      iconButton("Quitar", () => {
        if (inputs.length <= 1) {
          input.value = "";
          return;
        }
        const index = inputs.indexOf(input);
        inputs.splice(index, 1);
        row.remove();
      })
    );
    inputs.push(input);
    list.appendChild(row);
  };

  const initial = Array.isArray(initialCriteria) && initialCriteria.length
    ? initialCriteria
    : [""];
  initial.forEach((criterion) => addRow(criterion));

  const node = el(
    "div",
    { class: "stack" },
    list,
    el(
      "div",
      { class: "row" },
      iconButton("Añadir criterio", () => {
        if (inputs.length >= 20) {
          return;
        }
        addRow("");
      })
    ),
    el("span", { class: "field__hint" }, "Entre 1 y 20 criterios de 3 a 500 caracteres.")
  );

  const read = () =>
    inputs.map((input) => input.value.trim()).filter((value) => value.length > 0);

  return { node, read };
}
