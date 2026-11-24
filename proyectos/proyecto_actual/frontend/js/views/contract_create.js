/** Alta de contrato (modal). */

import { api, ApiError } from "../api.js";
import { alertBox, field, openModal, toast } from "../components.js";
import { el } from "../dom.js";
import { roleLabel } from "../format.js";
import { partiesEditor, sectionsEditor } from "../forms.js";
import { isAdmin } from "../permissions.js";

async function loadActiveUsers() {
  try {
    const payload = await api.listUsers({ limit: 200 });
    return (payload.users || []).filter((user) => user.status === "active");
  } catch {
    return [];
  }
}

export async function openCreateContractModal(ctx) {
  const users = isAdmin(ctx.user) ? await loadActiveUsers() : [];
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
  const sections = sectionsEditor([
    { key: "objeto", text: "" },
    { key: "alcance", text: "" },
  ]);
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

  const form = el(
    "form",
    { class: "form", attrs: { id: "create-contract-form", novalidate: true } },
    field("Título", title, { required: true, hint: "Entre 3 y 200 caracteres." }),
    field("Resumen del alcance", scope, {
      required: true,
      hint: "Entre 10 y 5 000 caracteres.",
    }),
    el("h3", { class: "card__title" }, "Contenido por secciones"),
    sections.node,
    el("h3", { class: "card__title" }, "Partes"),
    parties.node,
    membersBlock,
    errorBox
  );

  const modal = openModal({
    title: "Nuevo contrato",
    wide: true,
    body: form,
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
          const payload = {
            title: title.value.trim(),
            scope_summary: scope.value.trim(),
            content: { sections: sections.read() },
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
            toast("Contrato creado.", "success");
            modal.close();
            ctx.navigate(`#/contracts/${result.contract.id}`);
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
