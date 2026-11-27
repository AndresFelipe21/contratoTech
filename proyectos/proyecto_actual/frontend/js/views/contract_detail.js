/** Detalle del contrato: resumen, partes, versiones y entregables. */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  confirmDialog,
  emptyState,
  field,
  kpiCard,
  openModal,
  statusBadge,
  svgIcon,
  toast,
} from "../components.js";
import { el } from "../dom.js";
import {
  contractStatusLabel,
  formatDate,
  formatDateTime,
  memberRoleLabel,
  shortId,
} from "../format.js";
import { clausesEditor, clausesFromContent, sectionsFromContent } from "../forms.js";
import {
  canActivateVersion,
  canCreateVersion,
  canDeleteContract,
  canUpdateContract,
} from "../permissions.js";
import { renderDeliverablesPanel } from "./deliverable_view.js";
import { renderPaymentsPanel } from "./payment_view.js";
import { renderWarrantiesPanel } from "./warranty_view.js";

function renderContent(content) {
  const clauses = clausesFromContent(content);
  if (clauses.length) {
    return el(
      "div",
      { class: "sections" },
      ...clauses.map((clause, index) =>
        el(
          "div",
          { class: "section-block" },
          el(
            "div",
            { class: "row row--between" },
            el(
              "span",
              { class: "section-block__key" },
              `${index + 1}. ${clause.type === "condition" ? "Condición" : "Cláusula"}` +
                (clause.key ? ` · ${clause.key}` : "")
            ),
            clause.required ? el("span", { class: "small muted" }, "Obligatoria") : null
          ),
          el("strong", {}, clause.title),
          el("p", { class: "pre-wrap" }, clause.text || "")
        )
      )
    );
  }
  const sections = sectionsFromContent(content);
  if (sections.length) {
    return el(
      "div",
      { class: "sections" },
      ...sections.map((section) =>
        el(
          "div",
          { class: "section-block" },
          el("div", { class: "section-block__key" }, section.key || "Sección"),
          el("p", { class: "pre-wrap" }, section.text || "")
        )
      )
    );
  }
  return el("pre", { class: "pre" }, JSON.stringify(content ?? {}, null, 2));
}

function openVersionModal(version) {
  openModal({
    title: `Versión ${version.version_number}`,
    wide: true,
    body: el(
      "div",
      { class: "stack" },
      el(
        "dl",
        { class: "dl" },
        el("dt", {}, "Título"),
        el("dd", {}, version.title),
        el("dt", {}, "Resumen del alcance"),
        el("dd", {}, version.scope_summary),
        el("dt", {}, "Motivo del cambio"),
        el("dd", {}, version.change_reason),
        el("dt", {}, "Integridad SHA-256"),
        el("dd", { class: "mono small" }, version.content_sha256 || "—"),
        el("dt", {}, "Creada"),
        el("dd", {}, `${formatDateTime(version.created_at)} · ${shortId(version.created_by)}`)
      ),
      el("h3", { class: "card__title" }, "Contenido"),
      renderContent(version.content)
    ),
    actions: [{ label: "Cerrar", variant: "secondary", onClick: (close) => close() }],
  });
}

async function openSignaturesModal(ctx, contract, version) {
  let payload;
  try {
    payload = await api.listVersionSignatures(contract.id, version.version_number);
  } catch (error) {
    toast(
      error instanceof ApiError ? error.message : "No se pudieron cargar las firmas.",
      "error"
    );
    return;
  }
  const signatures = payload.signatures || [];
  const alreadySigned = signatures.some((sig) => sig.user_id === ctx.user.id);
  const consentInput = el("input", {
    class: "input",
    type: "text",
    value: `Acepto electronicamente el contenido integro de la version v${version.version_number} del contrato ${contract.code}.`,
    attrs: { minlength: 10, maxlength: 1000 },
  });
  const errorBox = el("div");

  const body = el(
    "div",
    { class: "stack" },
    el(
      "p",
      { class: "small muted" },
      "Firma electrónica con evidencia digital (Ley 527 de 1999 y Decreto 2364 de 2012)."
    ),
    el("div", { class: "small mono" }, `SHA-256 documento: ${payload.document_hash}`),
    signatures.length
      ? el(
          "div",
          { class: "stack" },
          ...signatures.map((sig) =>
            el(
              "div",
              { class: "section-block" },
              el("strong", {}, `${sig.signer_name} (${sig.signer_role})`),
              el("div", { class: "small muted" }, `${sig.signer_email} · ${formatDateTime(sig.signed_at)}`),
              el("div", { class: "small mono" }, `Evidencia: ${sig.evidence_hash}`)
            )
          )
        )
      : emptyState("Sin firmas registradas", "Ninguna parte ha firmado aún esta versión."),
    !alreadySigned && contract.status !== "closed"
      ? field("Declaración de consentimiento", consentInput, { required: true })
      : null,
    errorBox
  );

  const actions = [{ label: "Cerrar", variant: "secondary", onClick: (close) => close() }];
  if (!alreadySigned && contract.status !== "closed") {
    actions.push({
      label: "Firmar electrónicamente",
      onClick: async () => {
        errorBox.replaceChildren();
        try {
          await api.signVersion(contract.id, version.version_number, {
            consent_text: consentInput.value.trim(),
          });
          toast("Versión firmada electrónicamente.", "success");
          document.querySelector(".modal__close")?.click();
          await ctx.rerender();
        } catch (error) {
          errorBox.appendChild(
            alertBox(error instanceof ApiError ? error.message : "No se pudo firmar.")
          );
        }
      },
    });
  }

  openModal({
    title: `Firmas electrónicas · v${version.version_number}`,
    wide: true,
    body,
    actions,
  });
}

function openEditMetadataModal(ctx, contract) {
  const title = el("input", {
    class: "input",
    type: "text",
    value: contract.title,
    attrs: { maxlength: "200" },
  });
  const status = el(
    "select",
    { class: "select" },
    el("option", { value: "draft", selected: contract.status === "draft" }, "Borrador"),
    el("option", { value: "closed", selected: contract.status === "closed" }, "Cerrado")
  );
  if (contract.has_active_version) {
    status.querySelector('option[value="draft"]').disabled = true;
  }
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Editar metadatos",
    body: el(
      "form",
      { class: "form" },
      field("Título", title, { required: true }),
      field("Estado", status, {
        hint: "El estado «Vigente» solo se alcanza activando una versión.",
      }),
      el(
        "p",
        { class: "small muted" },
        "El cierre es definitivo: no se admiten cambios posteriores en el contrato."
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
          submitting = true;
          try {
            await api.updateContract(contract.id, {
              title: title.value.trim(),
              status: status.value,
            });
            toast("Metadatos actualizados.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError ? error.message : "No se pudo actualizar."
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

function openCreateVersionModal(ctx, contract, versions) {
  const base =
    versions.find((version) => version.version_number === contract.current_version_number) ||
    versions[versions.length - 1];
  const reason = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", maxlength: "2000", required: true },
  });
  const title = el("input", {
    class: "input",
    type: "text",
    value: base ? base.title : contract.title,
    attrs: { maxlength: "200" },
  });
  const scope = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", maxlength: "5000" },
    text: base ? base.scope_summary : "",
  });
  const clauses = clausesEditor(clausesFromContent(base ? base.content : null));
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Nueva versión",
    wide: true,
    body: el(
      "form",
      { class: "form" },
      el(
        "p",
        { class: "small muted" },
        `Se crea a partir de la versión ${base ? base.version_number : "actual"}. La versión anterior no se modifica.`
      ),
      field("Motivo del cambio", reason, {
        required: true,
        hint: "Entre 10 y 2 000 caracteres. Obligatorio para la trazabilidad.",
      }),
      field("Título", title, { required: true }),
      field("Resumen del alcance", scope, { required: true }),
      el("h3", { class: "card__title" }, "Cláusulas y condiciones"),
      el(
        "p",
        { class: "field__hint" },
        "El orden de la lista es el orden contractual. La versión anterior no se modifica."
      ),
      clauses.node,
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Crear versión",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!reason.value.trim()) {
            errorBox.appendChild(alertBox("El motivo del cambio es obligatorio."));
            return;
          }
          submitting = true;
          try {
            await api.createVersion(contract.id, {
              change_reason: reason.value.trim(),
              title: title.value.trim(),
              scope_summary: scope.value.trim(),
              content: { clauses: clauses.read() },
            });
            toast("Versión creada.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError ? error.message : "No se pudo crear la versión."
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

async function activateVersion(ctx, contract, version) {
  const confirmed = await confirmDialog({
    title: "Activar versión",
    message: `La versión ${version.version_number} pasará a ser la vigente y la anterior quedará reemplazada. ¿Continuar?`,
    confirmLabel: "Activar",
  });
  if (!confirmed) {
    return;
  }
  try {
    await api.activateVersion(contract.id, version.version_number);
    toast(`Versión ${version.version_number} activada.`, "success");
    await ctx.rerender();
  } catch (error) {
    toast(
      error instanceof ApiError ? error.message : "No se pudo activar la versión.",
      "error"
    );
  }
}

function renderSummary(contract) {
  return el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "grid grid--2" },
      el(
        "section",
        { class: "card" },
        el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Partes")),
        el(
          "div",
          { class: "card__body table-wrap" },
          el(
            "table",
            { class: "table" },
            el(
              "thead",
              {},
              el(
                "tr",
                {},
                el("th", { attrs: { scope: "col" } }, "Tipo"),
                el("th", { attrs: { scope: "col" } }, "Razón social"),
                el("th", { attrs: { scope: "col" } }, "Representante"),
                el("th", { attrs: { scope: "col" } }, "Contacto")
              )
            ),
            el(
              "tbody",
              {},
              ...contract.parties.map((party) =>
                el(
                  "tr",
                  {},
                  el("td", {}, party.party_type === "client" ? "Cliente" : "Desarrollador"),
                  el(
                    "td",
                    {},
                    party.legal_name,
                    party.tax_id ? el("div", { class: "small muted" }, party.tax_id) : null
                  ),
                  el("td", {}, party.representative),
                  el(
                    "td",
                    {},
                    party.email,
                    party.user_id
                      ? el("div", { class: "small muted mono" }, shortId(party.user_id))
                      : null
                  )
                )
              )
            )
          )
        )
      ),
      el(
        "section",
        { class: "card" },
        el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Miembros")),
        el(
          "div",
          { class: "card__body" },
          contract.members.length
            ? el(
                "ul",
                { class: "stack" },
                ...contract.members.map((member) =>
                  el(
                    "li",
                    { class: "row row--between" },
                    el("span", { class: "mono" }, shortId(member.user_id)),
                    statusBadge("neutral", memberRoleLabel(member.member_role))
                  )
                )
              )
            : el("p", { class: "muted" }, "Sin miembros registrados.")
        )
      )
    ),
    el(
      "section",
      { class: "card" },
      el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Metadatos")),
      el(
        "div",
        { class: "card__body" },
        el(
          "dl",
          { class: "dl" },
          el("dt", {}, "Código"),
          el("dd", { class: "mono" }, contract.code),
          el("dt", {}, "Estado"),
          el("dd", {}, statusBadge(contract.status, contractStatusLabel(contract.status))),
          el("dt", {}, "Versión vigente"),
          el(
            "dd",
            {},
            contract.has_active_version ? `v${contract.current_version_number}` : "Sin versión vigente"
          ),
          el("dt", {}, "Creado"),
          el("dd", {}, formatDateTime(contract.created_at)),
          el("dt", {}, "Actualizado"),
          el("dd", {}, formatDateTime(contract.updated_at)),
          el("dt", {}, "Creador"),
          el("dd", { class: "mono" }, shortId(contract.created_by))
        )
      )
    )
  );
}

function renderVersions(ctx, contract, versions) {
  if (!versions.length) {
    return emptyState("Sin versiones", "El contrato no tiene versiones registradas.");
  }
  return el(
    "section",
    { class: "card" },
    el(
      "div",
      { class: "card__head" },
      el("h2", { class: "card__title" }, "Historial de versiones"),
      el(
        "p",
        { class: "card__hint" },
        "Las versiones son inmutables: solo se crean nuevas."
      )
    ),
    el(
      "div",
      { class: "table-wrap" },
      el(
        "table",
        { class: "table" },
        el(
          "thead",
          {},
          el(
            "tr",
            {},
            el("th", { attrs: { scope: "col" } }, "Versión"),
            el("th", { attrs: { scope: "col" } }, "Título"),
            el("th", { attrs: { scope: "col" } }, "Motivo"),
            el("th", { attrs: { scope: "col" } }, "Creada"),
            el("th", { attrs: { scope: "col" } }, "Acciones")
          )
        ),
        el(
          "tbody",
          {},
          ...versions.map((version) => {
            const isCurrent = version.version_number === contract.current_version_number;
            const canActivate =
              !isCurrent &&
              contract.status !== "closed" &&
              canActivateVersion(ctx.user, contract);
            return el(
              "tr",
              {},
              el(
                "td",
                {},
                `v${version.version_number}`,
                isCurrent ? el("div", {}, statusBadge("active", "Vigente")) : null
              ),
              el("td", {}, version.title),
              el("td", { class: "small muted" }, version.change_reason),
              el("td", { class: "small muted" }, formatDateTime(version.created_at)),
              el(
                "td",
                {},
                el(
                  "div",
                  { class: "table__actions" },
                  el(
                    "button",
                    {
                      class: "btn btn--secondary btn--small",
                      type: "button",
                      onClick: () => openVersionModal(version),
                    },
                    "Ver"
                  ),
                  el(
                    "button",
                    {
                      class: "btn btn--secondary btn--small",
                      type: "button",
                      onClick: () => openSignaturesModal(ctx, contract, version),
                    },
                    "Firmas"
                  ),
                  canActivate
                    ? el(
                        "button",
                        {
                          class: "btn btn--small",
                          type: "button",
                          onClick: () => activateVersion(ctx, contract, version),
                        },
                        "Activar"
                      )
                    : null
                )
              )
            );
          })
        )
      )
    )
  );
}

let activePanelId = "resumen";
let activeContractId = null;

export async function renderContractDetail(ctx, contractId) {
  if (activeContractId !== contractId) {
    activeContractId = contractId;
    activePanelId = "resumen";
  }
  let contract;
  let versions;
  let deliverables;
  let warranties = [];
  let paymentData = { plan: null, installments: [], summary: null };
  let legalCheck = { warnings: [] };
  try {
    const [
      contractPayload,
      versionsPayload,
      deliverablesPayload,
      warrantiesPayload,
      paymentsPayload,
      legalPayload,
    ] = await Promise.all([
      api.getContract(contractId),
      api.listVersions(contractId),
      api.listDeliverables(contractId),
      api.listWarranties(contractId).catch(() => ({ warranties: [] })),
      api.getPayments(contractId).catch(() => ({ plan: null, installments: [], summary: null })),
      api.legalCheck(contractId).catch(() => ({ warnings: [] })),
    ]);
    contract = contractPayload.contract;
    versions = versionsPayload.versions || [];
    deliverables = deliverablesPayload.deliverables || [];
    warranties = warrantiesPayload.warranties || [];
    paymentData = paymentsPayload || { plan: null, installments: [], summary: null };
    legalCheck = legalPayload || { warnings: [] };
  } catch (error) {
    return el(
      "div",
      { class: "stack" },
      alertBox(
        error instanceof ApiError ? error.message : "No se pudo cargar el contrato."
      ),
      el("a", { class: "btn btn--secondary", href: "#/contracts" }, "Volver a contratos")
    );
  }

  const actions = [];
  actions.push(
    el(
      "button",
      {
        class: "btn btn--secondary",
        type: "button",
        onClick: () => {
          const exportPayload = {
            exported_at: new Date().toISOString(),
            contract,
            versions,
            deliverables,
          };
          const blob = new Blob(
            [JSON.stringify(exportPayload, null, 2)],
            { type: "application/json;charset=utf-8" }
          );
          const url = URL.createObjectURL(blob);
          const link = document.createElement("a");
          link.href = url;
          link.download = `${contract.code || contract.id}.json`;
          document.body.appendChild(link);
          link.click();
          link.remove();
          URL.revokeObjectURL(url);
        },
      },
      "Exportar JSON"
    ),
    el(
      "button",
      {
        class: "btn btn--secondary",
        type: "button",
        onClick: async () => {
          try {
            const response = await fetch(
              `/api/v1/contracts/${encodeURIComponent(contract.id)}/pdf`,
              { credentials: "same-origin", cache: "no-store" }
            );
            if (!response.ok) {
              throw new Error(`Error HTTP ${response.status}`);
            }
            const blob = await response.blob();
            const url = URL.createObjectURL(blob);
            const link = document.createElement("a");
            link.href = url;
            link.download = `${contract.code || contract.id}.pdf`;
            document.body.appendChild(link);
            link.click();
            link.remove();
            URL.revokeObjectURL(url);
            toast("PDF del contrato descargado.", "success");
          } catch {
            toast("No se pudo descargar el PDF del contrato.", "error");
          }
        },
      },
      "Imprimir / PDF"
    )
  );
  if (contract.status !== "closed" && canUpdateContract(ctx.user, contract)) {
    actions.push(
      el(
        "button",
        {
          class: "btn btn--secondary",
          type: "button",
          onClick: () => openEditMetadataModal(ctx, contract),
        },
        "Editar metadatos"
      )
    );
  }
  if (
    canDeleteContract(ctx.user, contract) &&
    deliverables.length === 0
  ) {
    actions.push(
      el(
        "button",
        {
          class: "btn btn--danger-outline",
          type: "button",
          onClick: async () => {
            const confirmed = await confirmDialog({
              title: "Eliminar borrador",
              message: `Se eliminará definitivamente el borrador ${contract.code}. Esta acción no se puede deshacer.`,
              confirmLabel: "Eliminar borrador",
              danger: true,
            });
            if (!confirmed) {
              return;
            }
            try {
              await api.deleteContract(contract.id);
              toast(`Borrador ${contract.code} eliminado.`, "success");
              ctx.navigate("#/contracts");
            } catch (error) {
              toast(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo eliminar el borrador.",
                "error"
              );
            }
          },
        },
        "Eliminar borrador"
      )
    );
  }
  if (contract.status !== "closed" && canCreateVersion(ctx.user, contract)) {
    actions.push(
      el(
        "button",
        {
          class: "btn",
          type: "button",
          onClick: () => openCreateVersionModal(ctx, contract, versions),
        },
        "Nueva versión"
      )
    );
  }

  const panelHost = el("div", { class: "tab-panel" });
  const tabs = [
    { id: "resumen", label: "Resumen" },
    { id: "versiones", label: `Versiones (${versions.length})` },
    { id: "entregables", label: `Entregables (${deliverables.length})` },
    { id: "pagos", label: `Pagos (${(paymentData.installments || []).length})` },
    { id: "garantias", label: `Garantías (${warranties.length})` },
  ];
  const tabButtons = tabs.map((tab) =>
    el(
      "button",
      {
        class: "tab",
        type: "button",
        dataset: { tab: tab.id },
        onClick: () => showTab(tab.id),
      },
      tab.label
    )
  );

  function showTab(id) {
    activePanelId = id;
    tabButtons.forEach((button) => {
      const active = button.dataset.tab === id;
      button.classList.toggle("is-active", active);
      button.setAttribute("aria-selected", active ? "true" : "false");
    });
    if (id === "resumen") {
      panelHost.replaceChildren(renderSummary(contract));
    } else if (id === "versiones") {
      panelHost.replaceChildren(renderVersions(ctx, contract, versions));
    } else if (id === "pagos") {
      panelHost.replaceChildren(
        renderPaymentsPanel(ctx, contract, deliverables, paymentData)
      );
    } else if (id === "garantias") {
      panelHost.replaceChildren(
        renderWarrantiesPanel(ctx, contract, versions, deliverables, warranties)
      );
    } else {
      panelHost.replaceChildren(
        renderDeliverablesPanel(ctx, contract, versions, deliverables)
      );
    }
  }

  const acceptedDeliverables = deliverables.filter((d) => d.status === "accepted").length;
  const deliverablePct = deliverables.length
    ? (acceptedDeliverables / deliverables.length) * 100
    : 0;
  const installments = paymentData.installments || [];
  const confirmedInstallments = installments.filter((i) => i.status === "confirmed").length;
  const paymentPct = installments.length
    ? (confirmedInstallments / installments.length) * 100
    : 0;
  const activeWarranties = warranties.filter((w) => w.status === "active" && !w.expired).length;

  const kpiStrip = el(
    "div",
    { class: "kpi-grid" },
    kpiCard({
      label: "Expediente",
      value: contract.has_active_version ? `v${contract.current_version_number}` : "Borrador",
      meta: `${versions.length} versión(es) · ${contractStatusLabel(contract.status)}`,
      icon: "file",
    }),
    kpiCard({
      label: "Entregables",
      value: `${acceptedDeliverables} / ${deliverables.length}`,
      meta: deliverables.length ? `${Math.round(deliverablePct)}% aceptados` : "Sin entregables aún",
      icon: "check",
      progress: deliverables.length ? deliverablePct : 0,
      tone: acceptedDeliverables === deliverables.length && deliverables.length > 0 ? "ok" : "brand",
    }),
    kpiCard({
      label: "Pagos",
      value: installments.length ? `${confirmedInstallments} / ${installments.length}` : "Sin plan",
      meta: installments.length
        ? `${Math.round(paymentPct)}% cuotas confirmadas`
        : "Sin cuotas programadas",
      icon: "credit-card",
      progress: installments.length ? paymentPct : 0,
      tone: confirmedInstallments === installments.length && installments.length > 0 ? "ok" : "brand",
    }),
    kpiCard({
      label: "Garantías",
      value: warranties.length ? `${activeWarranties} activa(s)` : "Sin registrar",
      meta: warranties.length
        ? `${warranties.length} período(s) registrado(s)`
        : "Configure cobertura y SLA",
      icon: "shield",
    })
  );

  const root = el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "breadcrumbs" },
      el("a", { href: "#/contracts" }, "Contratos"),
      el("span", { attrs: { "aria-hidden": "true" } }, "/"),
      el("span", {}, contract.code)
    ),
    el(
      "div",
      { class: "page-head" },
      el(
        "div",
        { class: "page-head__text" },
        el("h1", {}, contract.title),
        el(
          "div",
          { class: "meta-list" },
          el("span", {}, "Código ", el("strong", { class: "mono" }, contract.code)),
          statusBadge(contract.status, contractStatusLabel(contract.status)),
          el(
            "span",
            {},
            "Actualizado ",
            el("strong", {}, formatDate(contract.updated_at))
          )
        )
      ),
      actions.length ? el("div", { class: "page-head__actions" }, ...actions) : null
    ),
    kpiStrip,
    legalCheck.warnings && legalCheck.warnings.length
      ? alertBox(
          `Revisión legal (Ley 1480 / Ley 23): ${legalCheck.warnings
            .map((w) => `[${w.section}] ${w.message} (${w.norm})`)
            .join(" | ")}`,
          "warn"
        )
      : null,
    el(
      "div",
      { class: "card" },
      el(
        "div",
        { class: "tabs", attrs: { role: "tablist", "aria-label": "Secciones del contrato" } },
        ...tabButtons
      ),
      el("div", { class: "card__body" }, panelHost)
    )
  );

  showTab(activePanelId);
  return root;
}
