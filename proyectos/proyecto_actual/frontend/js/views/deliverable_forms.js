/** Formularios de entregables: alta, edición, envío y decisión. */

import { api, ApiError } from "../api.js";
import { alertBox, field, openModal, toast } from "../components.js";
import { el } from "../dom.js";
import { criteriaEditor } from "../forms.js";

function errorMessage(error, fallback) {
  return error instanceof ApiError ? error.message : fallback;
}

export function openCreateDeliverableModal(ctx, contract, versions) {
  const versionSelect = el(
    "select",
    { class: "select" },
    ...versions.map((version) =>
      el(
        "option",
        {
          value: String(version.version_number),
          selected: version.version_number === contract.current_version_number,
        },
        `v${version.version_number} · ${version.title}`
      )
    )
  );
  const title = el("input", {
    class: "input",
    type: "text",
    attrs: { maxlength: "200", required: true },
  });
  const description = el("textarea", {
    class: "textarea",
    attrs: { rows: "4", maxlength: "5000", required: true },
  });
  const criteria = criteriaEditor();
  const dueDate = el("input", { class: "input", type: "date" });
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Nuevo entregable",
    wide: true,
    body: el(
      "form",
      { class: "form" },
      el(
        "div",
        { class: "form-grid" },
        field("Versión del contrato", versionSelect, {
          required: true,
          hint: "El entregable queda ligado a una versión existente.",
        }),
        field("Fecha límite", dueDate, { hint: "Opcional. Formato AAAA-MM-DD." })
      ),
      field("Título", title, { required: true, hint: "Entre 3 y 200 caracteres." }),
      field("Descripción", description, {
        required: true,
        hint: "Entre 10 y 5 000 caracteres.",
      }),
      el("h3", { class: "card__title" }, "Criterios de aceptación"),
      criteria.node,
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Crear entregable",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          const criteriaValues = criteria.read();
          if (!title.value.trim() || !description.value.trim()) {
            errorBox.appendChild(
              alertBox("El título y la descripción son obligatorios.")
            );
            return;
          }
          if (!criteriaValues.length) {
            errorBox.appendChild(
              alertBox("Indique al menos un criterio de aceptación.")
            );
            return;
          }
          submitting = true;
          try {
            await api.createDeliverable(contract.id, {
              contract_version_number: Number(versionSelect.value),
              title: title.value.trim(),
              description: description.value.trim(),
              acceptance_criteria: criteriaValues,
              due_date: dueDate.value || null,
            });
            toast("Entregable creado.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(errorMessage(error, "No se pudo crear el entregable."))
            );
          } finally {
            submitting = false;
          }
        },
      },
    ],
  });
}

export function openEditDeliverableModal(ctx, contract, deliverable) {
  const title = el("input", {
    class: "input",
    type: "text",
    value: deliverable.title,
    attrs: { maxlength: "200" },
  });
  const description = el("textarea", {
    class: "textarea",
    attrs: { rows: "4", maxlength: "5000" },
    text: deliverable.description,
  });
  const criteria = criteriaEditor(deliverable.acceptance_criteria);
  const dueDate = el("input", {
    class: "input",
    type: "date",
    value: deliverable.due_date || "",
  });
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Editar entregable",
    wide: true,
    body: el(
      "form",
      { class: "form" },
      field("Título", title, { required: true }),
      field("Descripción", description, { required: true }),
      field("Fecha límite", dueDate, { hint: "Opcional." }),
      el("h3", { class: "card__title" }, "Criterios de aceptación"),
      criteria.node,
      el(
        "p",
        { class: "small muted" },
        "Solo se edita mientras el entregable está pendiente y sin envíos."
      ),
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Guardar cambios",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          const criteriaValues = criteria.read();
          if (!criteriaValues.length) {
            errorBox.appendChild(alertBox("Indique al menos un criterio de aceptación."));
            return;
          }
          submitting = true;
          try {
            await api.updateDeliverable(contract.id, deliverable.id, {
              title: title.value.trim(),
              description: description.value.trim(),
              acceptance_criteria: criteriaValues,
              due_date: dueDate.value || null,
            });
            toast("Entregable actualizado.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(errorMessage(error, "No se pudo actualizar el entregable."))
            );
          } finally {
            submitting = false;
          }
        },
      },
    ],
  });
}

export function openSubmitModal(ctx, contract, deliverable) {
  const note = el("textarea", {
    class: "textarea",
    attrs: { rows: "4", maxlength: "2000", required: true },
  });
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: `Enviar entrega · ${deliverable.title}`,
    body: el(
      "form",
      { class: "form" },
      field("Nota de entrega", note, {
        required: true,
        hint: "Entre 5 y 2 000 caracteres. Describa la evidencia y dónde consultarla.",
      }),
      el(
        "p",
        { class: "small muted" },
        "El envío es inmutable. El Cliente decide la aceptación; el autor no puede decidir."
      ),
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Enviar entrega",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!note.value.trim()) {
            errorBox.appendChild(alertBox("La nota de entrega es obligatoria."));
            return;
          }
          submitting = true;
          try {
            await api.submitDeliverable(contract.id, deliverable.id, {
              evidence_note: note.value.trim(),
            });
            toast("Entrega enviada.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(errorMessage(error, "No se pudo enviar la entrega."))
            );
          } finally {
            submitting = false;
          }
        },
      },
    ],
  });
}

export function openDecisionModal(ctx, contract, deliverable, submission) {
  const decision = el(
    "select",
    { class: "select" },
    el("option", { value: "accepted" }, "Aceptar"),
    el("option", { value: "rejected" }, "Rechazar")
  );
  const observations = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", maxlength: "2000" },
  });
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Decidir entrega",
    body: el(
      "form",
      { class: "form" },
      el(
        "p",
        { class: "small muted" },
        `Envío n.º ${submission.submission_number} de ${formatDateText(submission.submitted_at)}.`
      ),
      field("Decisión", decision, { required: true }),
      field("Observaciones", observations, {
        hint: "Obligatorias al rechazar. Entre 3 y 2 000 caracteres.",
      }),
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Registrar decisión",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          const value = observations.value.trim();
          if (decision.value === "rejected" && value.length < 3) {
            errorBox.appendChild(
              alertBox("El rechazo exige observaciones de al menos 3 caracteres.")
            );
            return;
          }
          submitting = true;
          try {
            await api.decideSubmission(
              contract.id,
              deliverable.id,
              submission.id,
              { decision: decision.value, observations: value || null }
            );
            toast(
              decision.value === "accepted" ? "Entrega aceptada." : "Entrega rechazada.",
              decision.value === "accepted" ? "success" : "warn"
            );
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(errorMessage(error, "No se pudo registrar la decisión."))
            );
          } finally {
            submitting = false;
          }
        },
      },
    ],
  });
}

function formatDateText(value) {
  if (!value) {
    return "—";
  }
  const date = new Date(value);
  return Number.isNaN(date.getTime())
    ? String(value)
    : new Intl.DateTimeFormat("es", { dateStyle: "medium", timeStyle: "short" }).format(date);
}
