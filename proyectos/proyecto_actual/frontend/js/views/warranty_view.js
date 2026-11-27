/** Panel de garantias, soporte, defectos post-entrega y correcciones. */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  emptyState,
  field,
  loading,
  openModal,
  statusBadge,
  toast,
} from "../components.js";
import { el } from "../dom.js";
import {
  correctionActionLabel,
  defectSeverityLabel,
  defectStatusLabel,
  formatDate,
  formatDateTime,
  shortId,
  warrantyStatusLabel,
} from "../format.js";
import {
  canManageWarranty,
  canReportDefect,
  canSubmitCorrection,
  canVerifyCorrection,
} from "../permissions.js";

function parseChannelsInput(raw) {
  return String(raw || "")
    .split(/[,\n]/)
    .map((item) => item.trim())
    .filter(Boolean);
}

function openWarrantyModal(ctx, contract, versions, deliverables, warranty = null) {
  const isEdit = Boolean(warranty);
  const versionSelect = el(
    "select",
    { class: "select", disabled: isEdit },
    ...versions.map((v) =>
      el(
        "option",
        {
          value: String(v.version_number),
          selected: isEdit
            ? v.version_number === warranty.contract_version_number
            : v.version_number === contract.current_version_number,
        },
        `v${v.version_number} · ${v.title}`
      )
    )
  );
  const deliverableSelect = el(
    "select",
    { class: "select", disabled: isEdit },
    el("option", { value: "" }, "Todo el contrato (sin entregable específico)"),
    ...deliverables.map((d) =>
      el(
        "option",
        {
          value: d.id,
          selected: isEdit && warranty.deliverable_id === d.id,
        },
        d.title
      )
    )
  );
  const titleInput = el("input", {
    class: "input",
    type: "text",
    value: warranty ? warranty.title : "",
    attrs: { placeholder: "Ej. Garantía de software fase 1", required: true },
  });
  const startInput = el("input", {
    class: "input",
    type: "date",
    value: warranty ? warranty.start_date : "",
    attrs: { required: true },
  });
  const endInput = el("input", {
    class: "input",
    type: "date",
    value: warranty ? warranty.end_date : "",
    attrs: { required: true },
  });
  const responseSlaInput = el("input", {
    class: "input",
    type: "number",
    value: warranty ? String(warranty.response_sla_hours) : "24",
    attrs: { min: 1, max: 8760, required: true },
  });
  const resolutionSlaInput = el("input", {
    class: "input",
    type: "number",
    value: warranty && warranty.resolution_sla_hours ? String(warranty.resolution_sla_hours) : "72",
    attrs: { min: 1, max: 8760 },
  });
  const channelsInput = el("input", {
    class: "input",
    type: "text",
    value: warranty ? (warranty.support_channels || []).join(", ") : "Mesa de ayuda, Correo electrónico",
    attrs: { placeholder: "Separados por coma: Correo, Mesa de ayuda", required: true },
  });
  const conditionsInput = el("textarea", {
    class: "textarea",
    attrs: {
      rows: 4,
      placeholder: "Horario de atención, alcance de soporte, exclusiones y requisitos de reporte.",
      required: true,
    },
  });
  conditionsInput.value = warranty ? warranty.support_conditions : "";

  const statusSelect = el(
    "select",
    { class: "select" },
    el("option", { value: "active", selected: warranty?.status === "active" }, "Activa"),
    el("option", { value: "suspended", selected: warranty?.status === "suspended" }, "Suspendida"),
    el("option", { value: "closed", selected: warranty?.status === "closed" }, "Cerrada")
  );

  const errorBox = el("div", {});
  const body = el(
    "div",
    { class: "stack" },
    errorBox,
    !isEdit ? field("Versión del contrato", versionSelect) : null,
    !isEdit ? field("Entregable cubierto (opcional)", deliverableSelect) : null,
    field("Título de la garantía", titleInput),
    el(
      "div",
      { class: "grid-2" },
      field("Inicio de garantía", startInput),
      field("Fin de garantía", endInput)
    ),
    el(
      "div",
      { class: "grid-2" },
      field("SLA primera respuesta (horas)", responseSlaInput),
      field("SLA resolución (horas, opcional)", resolutionSlaInput)
    ),
    field("Canales de soporte (separados por coma)", channelsInput),
    field("Condiciones de soporte", conditionsInput),
    isEdit ? field("Estado de la garantía", statusSelect) : null
  );

  openModal({
    title: isEdit ? "Editar garantía y soporte" : "Registrar período de garantía",
    wide: true,
    body,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: isEdit ? "Guardar cambios" : "Registrar garantía",
        onClick: async (close) => {
          errorBox.replaceChildren();
          const payload = {
            title: titleInput.value,
            start_date: startInput.value,
            end_date: endInput.value,
            support_conditions: conditionsInput.value,
            support_channels: parseChannelsInput(channelsInput.value),
            response_sla_hours: Number(responseSlaInput.value),
            resolution_sla_hours: resolutionSlaInput.value
              ? Number(resolutionSlaInput.value)
              : null,
          };
          try {
            if (isEdit) {
              payload.status = statusSelect.value;
              await api.updateWarranty(contract.id, warranty.id, payload);
              toast("Garantía actualizada.", "success");
            } else {
              payload.contract_version_number = Number(versionSelect.value);
              payload.deliverable_id = deliverableSelect.value || null;
              await api.createWarranty(contract.id, payload);
              toast("Período de garantía registrado.", "success");
            }
            close();
            ctx.rerender();
          } catch (error) {
            errorBox.replaceChildren(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo guardar la garantía."
              )
            );
          }
        },
      },
    ],
  });
}

function openReportDefectModal(ctx, contract, warranty, deliverables) {
  const titleInput = el("input", {
    class: "input",
    type: "text",
    attrs: { placeholder: "Ej. Error al exportar reporte PDF", required: true },
  });
  const severitySelect = el(
    "select",
    { class: "select" },
    el("option", { value: "critical" }, "Crítica"),
    el("option", { value: "high" }, "Alta"),
    el("option", { value: "medium", selected: true }, "Media"),
    el("option", { value: "low" }, "Baja")
  );
  const deliverableSelect = el(
    "select",
    { class: "select" },
    el("option", { value: "" }, "Usar cobertura general de la garantía"),
    ...deliverables.map((d) =>
      el(
        "option",
        { value: d.id, selected: warranty.deliverable_id === d.id },
        d.title
      )
    )
  );
  const descInput = el("textarea", {
    class: "textarea",
    attrs: {
      rows: 4,
      placeholder: "Pasos para reproducir el defecto, comportamiento esperado y observado.",
      required: true,
    },
  });
  const errorBox = el("div", {});

  openModal({
    title: "Reportar defecto posterior a la entrega",
    wide: true,
    body: el(
      "div",
      { class: "stack" },
      errorBox,
      field("Título del defecto", titleInput),
      el(
        "div",
        { class: "grid-2" },
        field("Severidad", severitySelect),
        field("Entregable afectado (opcional)", deliverableSelect)
      ),
      field("Descripción detallada", descInput)
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Reportar defecto",
        onClick: async (close) => {
          errorBox.replaceChildren();
          try {
            await api.reportWarrantyDefect(contract.id, warranty.id, {
              title: titleInput.value,
              severity: severitySelect.value,
              deliverable_id: deliverableSelect.value || null,
              description: descInput.value,
            });
            toast("Defecto reportado en garantía.", "success");
            close();
            ctx.rerender();
          } catch (error) {
            errorBox.replaceChildren(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo reportar el defecto."
              )
            );
          }
        },
      },
    ],
  });
}

function openCorrectionModal(ctx, contract, warranty, defect) {
  const options =
    defect.status === "rejected"
      ? [el("option", { value: "reopened" }, "Reabrir defecto")]
      : [
          el("option", { value: "diagnosis" }, "Registrar diagnóstico (en atención)"),
          el("option", { value: "fix_submitted", selected: true }, "Enviar corrección"),
          el("option", { value: "defect_rejected" }, "Rechazar defecto (fuera de alcance)"),
        ];
  const actionSelect = el("select", { class: "select" }, ...options);
  const summaryInput = el("textarea", {
    class: "textarea",
    attrs: {
      rows: 3,
      placeholder: "Descripción técnica de la causa raíz o corrección aplicada.",
      required: true,
    },
  });
  const evidenceInput = el("input", {
    class: "input",
    type: "text",
    attrs: { placeholder: "Commit, PR, registro de pruebas o evidencia (opcional)" },
  });
  const errorBox = el("div", {});

  openModal({
    title: `Gestionar corrección · Defecto #${defect.defect_number}`,
    body: el(
      "div",
      { class: "stack" },
      errorBox,
      field("Acción", actionSelect),
      field("Resumen técnico", summaryInput),
      field("Evidencia (opcional)", evidenceInput)
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Registrar acción",
        onClick: async (close) => {
          errorBox.replaceChildren();
          try {
            await api.addDefectCorrection(contract.id, warranty.id, defect.id, {
              action_type: actionSelect.value,
              summary: summaryInput.value,
              evidence_note: evidenceInput.value || null,
            });
            toast("Corrección registrada.", "success");
            close();
            ctx.rerender();
          } catch (error) {
            errorBox.replaceChildren(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo registrar la corrección."
              )
            );
          }
        },
      },
    ],
  });
}

function openVerifyModal(ctx, contract, warranty, defect) {
  const decisionSelect = el(
    "select",
    { class: "select" },
    el("option", { value: "true" }, "Aprobar corrección (defecto verificado)"),
    el("option", { value: "false" }, "Rechazar corrección (devolver a atención)")
  );
  const summaryInput = el("textarea", {
    class: "textarea",
    attrs: {
      rows: 3,
      placeholder: "Resultado de la validación realizada por el cliente.",
      required: true,
    },
  });
  const evidenceInput = el("input", {
    class: "input",
    type: "text",
    attrs: { placeholder: "Evidencia de prueba o validación (opcional)" },
  });
  const errorBox = el("div", {});

  openModal({
    title: `Verificar corrección · Defecto #${defect.defect_number}`,
    body: el(
      "div",
      { class: "stack" },
      errorBox,
      field("Resultado de verificación", decisionSelect),
      field("Observaciones de verificación", summaryInput),
      field("Evidencia (opcional)", evidenceInput)
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Confirmar verificación",
        onClick: async (close) => {
          errorBox.replaceChildren();
          try {
            await api.verifyDefectCorrection(contract.id, warranty.id, defect.id, {
              approved: decisionSelect.value === "true",
              summary: summaryInput.value,
              evidence_note: evidenceInput.value || null,
            });
            toast("Verificación registrada.", "success");
            close();
            ctx.rerender();
          } catch (error) {
            errorBox.replaceChildren(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo verificar la corrección."
              )
            );
          }
        },
      },
    ],
  });
}

async function loadCorrections(container, ctx, contract, warranty, defect) {
  container.replaceChildren(loading("Cargando correcciones…"));
  try {
    const payload = await api.listDefectCorrections(
      contract.id,
      warranty.id,
      defect.id
    );
    const items = payload.corrections || [];
    if (!items.length) {
      container.replaceChildren(
        el("p", { class: "small muted" }, "Aún no hay correcciones registradas.")
      );
      return;
    }
    container.replaceChildren(
      el(
        "div",
        { class: "timeline" },
        ...items.map((c) =>
          el(
            "div",
            { class: "timeline__item" },
            el(
              "div",
              { class: "row row--between" },
              el("strong", {}, `#${c.correction_number} · ${correctionActionLabel(c.action_type)}`),
              el(
                "span",
                { class: "small muted" },
                `${formatDateTime(c.created_at)} · ${shortId(c.created_by)}`
              )
            ),
            el("p", { class: "pre-wrap" }, c.summary),
            c.evidence_note
              ? el("p", { class: "small muted" }, `Evidencia: ${c.evidence_note}`)
              : null
          )
        )
      )
    );
  } catch (error) {
    container.replaceChildren(
      alertBox(
        error instanceof ApiError
          ? error.message
          : "No se pudo cargar el historial de correcciones."
      )
    );
  }
}

async function loadDefects(container, ctx, contract, warranty) {
  container.replaceChildren(loading("Cargando defectos…"));
  try {
    const payload = await api.listWarrantyDefects(contract.id, warranty.id);
    const defects = payload.defects || [];
    if (!defects.length) {
      container.replaceChildren(
        el("p", { class: "small muted" }, "No hay defectos reportados en esta garantía.")
      );
      return;
    }
    container.replaceChildren(
      el(
        "div",
        { class: "stack" },
        ...defects.map((defect) => {
          const correctionsBox = el("div", {});
          const toggleBtn = el(
            "button",
            {
              class: "btn btn--secondary btn--small",
              type: "button",
              onClick: () => {
                if (correctionsBox.dataset.loaded === "1") {
                  correctionsBox.hidden = !correctionsBox.hidden;
                } else {
                  correctionsBox.dataset.loaded = "1";
                  loadCorrections(correctionsBox, ctx, contract, warranty, defect);
                }
              },
            },
            "Ver correcciones"
          );

          const actions = [toggleBtn];
          if (
            canSubmitCorrection(ctx.user, contract) &&
            !["verified", "closed"].includes(defect.status)
          ) {
            actions.push(
              el(
                "button",
                {
                  class: "btn btn--small",
                  type: "button",
                  onClick: () => openCorrectionModal(ctx, contract, warranty, defect),
                },
                "Gestionar corrección"
              )
            );
          }
          if (
            defect.status === "fix_submitted" &&
            canVerifyCorrection(ctx.user, contract)
          ) {
            actions.push(
              el(
                "button",
                {
                  class: "btn btn--small",
                  type: "button",
                  onClick: () => openVerifyModal(ctx, contract, warranty, defect),
                },
                "Verificar corrección"
              )
            );
          }
          if (defect.status === "rejected") {
            actions.push(
              el(
                "button",
                {
                  class: "btn btn--secondary btn--small",
                  type: "button",
                  onClick: () => {
                    toast("Radica un reclamo de garantía indicando el contrato.", "info");
                    ctx.navigate("#/legal");
                  },
                },
                "Escalar a PQRS (Ley 1480)"
              )
            );
          }

          return el(
            "div",
            { class: "section-block" },
            el(
              "div",
              { class: "row row--between" },
              el("strong", {}, `Defecto #${defect.defect_number} · ${defect.title}`),
              el(
                "div",
                { class: "row" },
                statusBadge(defect.severity, `Severidad: ${defectSeverityLabel(defect.severity)}`),
                statusBadge(defect.status, defectStatusLabel(defect.status))
              )
            ),
            el(
              "div",
              { class: "small muted" },
              `Reportado ${formatDateTime(defect.reported_at)} · ${shortId(defect.reported_by)}`
            ),
            el("p", { class: "pre-wrap" }, defect.description),
            el("div", { class: "row" }, ...actions),
            correctionsBox
          );
        })
      )
    );
  } catch (error) {
    container.replaceChildren(
      alertBox(
        error instanceof ApiError
          ? error.message
          : "No se pudieron cargar los defectos."
      )
    );
  }
}

export function renderWarrantiesPanel(
  ctx,
  contract,
  versions,
  deliverables,
  warranties
) {
  const headerActions = [];
  if (contract.status !== "closed" && canManageWarranty(ctx.user, contract)) {
    headerActions.push(
      el(
        "button",
        {
          class: "btn",
          type: "button",
          onClick: () => openWarrantyModal(ctx, contract, versions, deliverables),
        },
        "Registrar garantía"
      )
    );
  }

  const list = warranties.length
    ? el(
        "div",
        { class: "stack" },
        ...warranties.map((warranty) => {
          const defectsBox = el("div", {});
          loadDefects(defectsBox, ctx, contract, warranty);

          const cardActions = [];
          if (
            warranty.status === "active" &&
            !warranty.expired &&
            canReportDefect(ctx.user, contract)
          ) {
            cardActions.push(
              el(
                "button",
                {
                  class: "btn btn--small",
                  type: "button",
                  onClick: () =>
                    openReportDefectModal(ctx, contract, warranty, deliverables),
                },
                "Reportar defecto"
              )
            );
          }
          if (
            contract.status !== "closed" &&
            warranty.status !== "closed" &&
            canManageWarranty(ctx.user, contract)
          ) {
            cardActions.push(
              el(
                "button",
                {
                  class: "btn btn--secondary btn--small",
                  type: "button",
                  onClick: () =>
                    openWarrantyModal(ctx, contract, versions, deliverables, warranty),
                },
                "Editar garantía / soporte"
              )
            );
          }

          return el(
            "div",
            { class: "card" },
            el(
              "div",
              { class: "card__body stack" },
              el(
                "div",
                { class: "row row--between" },
                el(
                  "div",
                  {},
                  el("h3", { class: "card__title" }, warranty.title),
                  el(
                    "div",
                    { class: "small muted" },
                    `Versión v${warranty.contract_version_number} · Vigencia: ${formatDate(
                      warranty.start_date
                    )} al ${formatDate(warranty.end_date)}`
                  )
                ),
                el(
                  "div",
                  { class: "row" },
                  warranty.expired
                    ? statusBadge("rejected", "Vencida")
                    : null,
                  statusBadge(warranty.status, warrantyStatusLabel(warranty.status))
                )
              ),
              el(
                "div",
                { class: "warranty-specs" },
                el(
                  "div",
                  { class: "warranty-specs__item" },
                  el("span", { class: "warranty-specs__label" }, "SLA Primera Respuesta"),
                  el("span", { class: "warranty-specs__val" }, `${warranty.response_sla_hours} horas`)
                ),
                el(
                  "div",
                  { class: "warranty-specs__item" },
                  el("span", { class: "warranty-specs__label" }, "SLA Resolución"),
                  el(
                    "span",
                    { class: "warranty-specs__val" },
                    warranty.resolution_sla_hours ? `${warranty.resolution_sla_hours} horas` : "Según alcance"
                  )
                ),
                el(
                  "div",
                  { class: "warranty-specs__item" },
                  el("span", { class: "warranty-specs__label" }, "Canales de soporte"),
                  el(
                    "div",
                    { class: "chip-list" },
                    ...(warranty.support_channels || []).map((ch) =>
                      el("span", { class: "chip" }, ch)
                    )
                  )
                )
              ),
              el(
                "div",
                {},
                el("strong", { class: "small" }, "Condiciones de soporte"),
                el("p", { class: "pre-wrap" }, warranty.support_conditions)
              ),
              cardActions.length ? el("div", { class: "row" }, ...cardActions) : null,
              el("h4", { class: "card__title" }, "Defectos posteriores a la entrega"),
              defectsBox
            )
          );
        })
      )
    : emptyState(
        "Sin períodos de garantía registrados",
        "Registre el período de garantía, condiciones de soporte y seguimiento de defectos post-entrega."
      );

  return el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "row row--between" },
      el("p", { class: "muted" }, "Períodos de garantía, condiciones de soporte y defectos post-entrega."),
      ...headerActions
    ),
    list
  );
}
