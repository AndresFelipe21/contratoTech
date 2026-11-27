/** Alta de contrato (modal). */

import { api, ApiError } from "../api.js";
import { alertBox, field, openModal, toast } from "../components.js";
import { el } from "../dom.js";
import { roleLabel } from "../format.js";
import { partiesEditor, clausesEditor } from "../forms.js";
import { ROLE, isAdmin } from "../permissions.js";

const LEGAL_REFERENCE_GUIDE = [
  {
    section: "1. Objeto, alcance y evidencia digital",
    norms: "Ley 527/1999 (Arts. 5, 7, 8, 10) · Decreto 2364/2012",
    summary:
      "Reconoce validez jurídica y probatoria a las versiones inmutables, mensajes de datos y firmas electrónicas del contrato.",
  },
  {
    section: "2. Propiedad intelectual, marcas e IA",
    norms: "Ley 23/1982 · Decisión Andina 351/1993 · Ley 1915/2018 · Decisión 486/2000",
    summary:
      "Los derechos morales de autor son irrenunciables; solo se transfieren los patrimoniales. Documente licencias de terceros y aporte humano en IA.",
  },
  {
    section: "3. Honorarios y condiciones de pago",
    norms: "Const. Arts. 334-335 · Ley 1735/2014 · Decreto 1357/2018 · C.P. Art. 316",
    summary:
      "Registro documental de obligaciones económicas directas entre las partes. ContratoTech no capta, custodia ni intermedia dinero.",
  },
  {
    section: "4. Garantías y soporte post-entrega",
    norms: "Ley 1480/2011 (Arts. 6-8, 42-43) · Ley 2439/2024",
    summary:
      "Garantía mínima de calidad e idoneidad; prohíbe cláusulas abusivas de renuncia total de garantía y habilita el canal PQRS.",
  },
  {
    section: "5. Protección de datos personales e IA",
    norms: "Const. Art. 15 · Ley 1581/2012 · Decreto 1377/2013 Art. 25 · Circular SIC 002/2024",
    summary:
      "Exige autorización previa, expresa e informada para tratamiento o transmisión de datos personales y uso en sistemas de IA.",
  },
  {
    section: "6. Confidencialidad y seguridad informática",
    norms: "Ley 1273/2009 · C.P. Arts. 269A–269I",
    summary:
      "Reserva sobre información técnica y documental; prevención de acceso abusivo o interceptación de datos.",
  },
];

function buildLegalAside() {
  return el(
    "aside",
    { class: "legal-aside", attrs: { "aria-label": "Marco legal y normas aplicables" } },
    el("h3", { class: "card__title" }, "Leyes, cláusulas y normas aplicables"),
    el(
      "p",
      { class: "small muted" },
      "Referencia normativa colombiana que rige cada sección del contrato en ContratoTech."
    ),
    ...LEGAL_REFERENCE_GUIDE.map((item) =>
      el(
        "div",
        { class: "legal-aside__item" },
        el("div", { class: "legal-aside__title" }, item.section),
        el("div", { class: "legal-aside__norms" }, item.norms),
        el("div", { class: "legal-aside__desc" }, item.summary)
      )
    )
  );
}

async function loadActiveUsers() {
  try {
    const payload = await api.listUsers({ limit: 200 });
    return (payload.users || []).filter((user) => user.status === "active");
  } catch {
    return [];
  }
}

async function loadClausesCatalog() {
  try {
    const payload = await api.listClauses();
    return Array.isArray(payload.clauses) ? payload.clauses : [];
  } catch {
    return [];
  }
}

export async function openCreateContractModal(ctx) {
  const [users, catalog] = await Promise.all([
    isAdmin(ctx.user) ? loadActiveUsers() : Promise.resolve([]),
    loadClausesCatalog(),
  ]);
  const memberSelections = [];

  const title = el("input", {
    class: "input",
    type: "text",
    attrs: { maxlength: "200", required: true },
  });
  const scope = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", maxlength: "5000", required: true },
  });
  const initialClauses = catalog.length
    ? catalog
        .filter((clause) => clause.required)
        .map((clause) => ({
          key: clause.key,
          type: "clause",
          title: clause.title,
          text: clause.default_text || "",
          required: true,
        }))
    : [
        { key: "objeto", type: "clause", title: "Objeto del contrato", text: "", required: true },
        { key: "alcance", type: "clause", title: "Alcance y entregables", text: "", required: true },
        {
          key: "propiedad_intelectual",
          type: "clause",
          title: "Propiedad intelectual",
          text: "",
          required: true,
        },
        { key: "pagos", type: "clause", title: "Honorarios y forma de pago", text: "", required: true },
        { key: "garantias", type: "clause", title: "Garantías y soporte", text: "", required: true },
        { key: "confidencialidad", type: "clause", title: "Confidencialidad", text: "", required: true },
      ];
  const clauses = clausesEditor(initialClauses);
  const parties = partiesEditor();
  const errorBox = el("div");
  let submitting = false;

  const membersBlock = isAdmin(ctx.user)
    ? el(
        "fieldset",
        { class: "fieldset" },
        el("legend", { class: "fieldset__legend" }, "Miembros del contrato"),
        el(
          "p",
          { class: "field__hint" },
          "El creador se agrega automáticamente como miembro. Puede añadir otros usuarios activos."
        ),
        users.length
          ? el(
              "div",
              { class: "stack" },
              ...users.map((user) => {
                const checkbox = el("input", { type: "checkbox", value: user.id });
                const role = el(
                  "select",
                  { class: "select", attrs: { "aria-label": `Rol de ${user.display_name}` } },
                  el("option", { value: "client" }, "Cliente"),
                  el("option", { value: "developer" }, "Desarrollador"),
                  el("option", { value: "reviewer" }, "Revisor")
                );
                memberSelections.push({ checkbox, role });
                return el(
                  "div",
                  { class: "row row--between" },
                  el(
                    "label",
                    { class: "checkbox" },
                    checkbox,
                    el(
                      "span",
                      {},
                      user.display_name,
                      el("span", { class: "small muted" }, ` · ${user.email} · ${roleLabel(user.role)}`)
                    )
                  ),
                  role
                );
              })
            )
          : el("p", { class: "small muted" }, "No hay otros usuarios activos disponibles.")
      )
    : null;

  const canSetPaymentPlan = [ROLE.ADMIN, ROLE.CLIENT].includes(ctx.user?.role);
  const paymentAmount = el("input", {
    class: "input",
    type: "number",
    attrs: { min: "1", step: "0.01", placeholder: "Ej. 5000000" },
  });
  const paymentCurrency = el(
    "select",
    { class: "select" },
    el("option", { value: "COP" }, "COP (Pesos colombianos)"),
    el("option", { value: "USD" }, "USD (Dólares)")
  );
  const paymentTerms = el("textarea", {
    class: "textarea",
    attrs: {
      rows: "2",
      placeholder: "Ej. 50% de anticipo al iniciar y 50% contra aceptación del entregable final.",
    },
  });

  const paymentBlock = canSetPaymentPlan
    ? el(
        "fieldset",
        { class: "fieldset" },
        el("legend", { class: "fieldset__legend" }, "Condiciones de pago (opcional)"),
        el(
          "p",
          { class: "field__hint" },
          "Puede definir desde ahora el valor contractual y las condiciones de pago, o configurarlos luego en la pestaña Pagos."
        ),
        el(
          "div",
          { class: "grid-2" },
          field("Valor total del contrato", paymentAmount),
          field("Moneda", paymentCurrency)
        ),
        field("Condiciones de pago", paymentTerms, {
          hint: "Mínimo 5 caracteres si define un valor contractual.",
        })
      )
    : el(
        "fieldset",
        { class: "fieldset" },
        el("legend", { class: "fieldset__legend" }, "Condiciones de pago"),
        el(
          "p",
          { class: "small muted" },
          "El texto de la cláusula «Honorarios y forma de pago» define las condiciones acordadas. Una vez creado el contrato, el Cliente (AC-02) o Administrador (AC-01) podrá registrar el valor contractual y las cuotas en la pestaña Pagos."
        )
      );

  const form = el(
    "form",
    { class: "form", attrs: { id: "create-contract-form", novalidate: true } },
    field("Título", title, { required: true, hint: "Entre 3 y 200 caracteres." }),
    field("Resumen del alcance", scope, {
      required: true,
      hint: "Entre 10 y 5 000 caracteres.",
    }),
    el("h3", { class: "card__title" }, "Cláusulas y condiciones"),
    el(
      "p",
      { class: "field__hint" },
      "El orden de la lista es el orden contractual. Puede reordenar con Subir y Bajar."
    ),
    clauses.node,
    paymentBlock,
    el("h3", { class: "card__title" }, "Partes"),
    parties.node,
    membersBlock,
    errorBox
  );

  const layout = el("div", { class: "contract-create-layout" }, form, buildLegalAside());

  const modal = openModal({
    title: "Nuevo contrato",
    wide: true,
    body: layout,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Crear contrato",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!title.value.trim() || !scope.value.trim()) {
            errorBox.appendChild(
              alertBox("El título y el resumen del alcance son obligatorios.")
            );
            return;
          }
          const rawAmount = paymentAmount.value.trim();
          const rawTerms = paymentTerms.value.trim();
          if (canSetPaymentPlan && rawAmount && !rawTerms) {
            errorBox.appendChild(
              alertBox("Si indica el valor del contrato, describa también las condiciones de pago.")
            );
            return;
          }
          const payload = {
            title: title.value.trim(),
            scope_summary: scope.value.trim(),
            content: { clauses: clauses.read() },
            parties: parties.read(),
            members: memberSelections
              .filter(({ checkbox }) => checkbox.checked)
              .map(({ checkbox, role }) => ({
                user_id: checkbox.value,
                member_role: role.value,
              })),
          };
          submitting = true;
          try {
            const result = await api.createContract(payload);
            const createdId = result.contract.id;
            if (canSetPaymentPlan && rawAmount && rawTerms) {
              try {
                await api.savePaymentPlan(createdId, {
                  total_amount: rawAmount,
                  currency: paymentCurrency.value,
                  payment_terms: rawTerms,
                });
              } catch (payError) {
                toast(
                  payError instanceof ApiError
                    ? `Contrato creado, pero el plan de pagos no se guardó: ${payError.message}`
                    : "Contrato creado, pero no se pudo guardar el plan de pagos inicial.",
                  "warn"
                );
              }
            }
            toast("Contrato creado.", "success");
            modal.close();
            ctx.navigate(`#/contracts/${createdId}`);
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo crear el contrato."
              )
            );
          } finally {
            submitting = false;
          }
        },
      },
    ],
  });
}
