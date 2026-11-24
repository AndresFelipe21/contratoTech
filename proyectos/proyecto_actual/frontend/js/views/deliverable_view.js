/** Panel de entregables de un contrato. */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  emptyState,
  loading,
  statusBadge,
} from "../components.js";
import { el } from "../dom.js";
import {
  decisionLabel,
  deliverableStatusLabel,
  formatDate,
  formatDateTime,
  shortId,
} from "../format.js";
import {
  canCreateDeliverable,
  canDecideDeliverable,
  canSubmitDeliverable,
  canUpdateDeliverable,
} from "../permissions.js";
import {
  openCreateDeliverableModal,
  openDecisionModal,
  openEditDeliverableModal,
  openSubmitModal,
} from "./deliverable_forms.js";

function renderSubmission(ctx, contract, deliverable, submission) {
  const decision = submission.decision;
  const block = el(
    "div",
    { class: "submission" },
    el(
      "div",
      { class: "row row--between" },
      el(
        "div",
        {},
        el("strong", {}, `Envío n.º ${submission.submission_number}`),
        el(
          "div",
          { class: "small muted" },
          `${formatDateTime(submission.submitted_at)} · ${shortId(submission.submitted_by)}`
        )
      ),
      statusBadge(
        decision ? decision.decision : submission.status,
        decision ? decisionLabel(decision.decision) : "Pendiente de decisión"
      )
    ),
    el("p", { class: "pre-wrap" }, submission.evidence_note)
  );

  if (decision) {
    block.appendChild(
      el(
        "div",
        { class: "submission__decision" },
        el(
          "div",
          { class: "small muted" },
          `Decidido ${formatDateTime(decision.decided_at)} · ${shortId(decision.decided_by)}`
        ),
        decision.observations
          ? el("p", { class: "pre-wrap" }, decision.observations)
          : el("p", { class: "small muted" }, "Sin observaciones.")
      )
    );
  } else if (canDecideDeliverable(ctx.user, contract, submission)) {
    block.appendChild(
      el(
        "div",
        { class: "row" },
        el(
          "button",
          {
            class: "btn btn--small",
            type: "button",
            onClick: () => openDecisionModal(ctx, contract, deliverable, submission),
          },
          "Decidir entrega"
        )
      )
    );
  }

  return block;
}

async function loadSubmissions(container, ctx, contract, deliverable) {
  container.replaceChildren(loading("Cargando envíos…"));
  try {
    const payload = await api.listSubmissions(contract.id, deliverable.id);
    const submissions = payload.submissions || [];
    if (!submissions.length) {
      container.replaceChildren(
        el("p", { class: "small muted" }, "El entregable todavía no tiene envíos.")
      );
      return;
    }
    container.replaceChildren(
      ...submissions.map((submission) =>
        renderSubmission(ctx, contract, deliverable, submission)
      )
    );
  } catch (error) {
    container.replaceChildren(
      alertBox(
        error instanceof ApiError ? error.message : "No se pudieron cargar los envíos."
      )
    );
  }
}

function renderDeliverableCard(ctx, contract, deliverable) {
  const submissionsBox = el("div", { class: "stack", hidden: true });
  let loaded = false;

  const toggleButton = el(
    "button",
    {
      class: "btn btn--secondary btn--small",
      type: "button",
      onClick: async () => {
        const willShow = submissionsBox.hidden;
        submissionsBox.hidden = !willShow;
        toggleButton.textContent = willShow ? "Ocultar envíos" : "Ver envíos";
        if (willShow && !loaded) {
          loaded = true;
          await loadSubmissions(submissionsBox, ctx, contract, deliverable);
        }
      },
    },
    "Ver envíos"
  );

  const actions = [toggleButton];

  if (canUpdateDeliverable(ctx.user, contract, deliverable)) {
    actions.push(
      el(
        "button",
        {
          class: "btn btn--secondary btn--small",
          type: "button",
          onClick: () => openEditDeliverableModal(ctx, contract, deliverable),
        },
        "Editar"
      )
    );
  }

  const canSubmit =
    canSubmitDeliverable(ctx.user, contract) &&
    !["accepted", "submitted"].includes(deliverable.status);
  if (canSubmit) {
    actions.push(
      el(
        "button",
        {
          class: "btn btn--small",
          type: "button",
          onClick: () => openSubmitModal(ctx, contract, deliverable),
        },
        "Enviar entrega"
      )
    );
  }

  return el(
    "article",
    { class: "deliverable-card" },
    el(
      "div",
      { class: "deliverable-card__head" },
      el(
        "div",
        {},
        el("strong", {}, deliverable.title),
        el(
          "div",
          { class: "small muted" },
          `Versión v${deliverable.contract_version_number} · Creado ${formatDateTime(
            deliverable.created_at
          )}`
        )
      ),
      el(
        "div",
        { class: "row" },
        deliverable.overdue
          ? statusBadge("danger", "Plazo vencido")
          : null,
        statusBadge(deliverable.status, deliverableStatusLabel(deliverable.status))
      )
    ),
    el(
      "div",
      { class: "deliverable-card__body" },
      el("p", { class: "pre-wrap" }, deliverable.description),
      el(
        "div",
        {},
        el("h4", { class: "small" }, "Criterios de aceptación"),
        el(
          "ol",
          { class: "criteria" },
          ...deliverable.acceptance_criteria.map((criterion) =>
            el("li", {}, criterion)
          )
        )
      ),
      el(
        "div",
        { class: "meta-list" },
        el(
          "span",
          {},
          "Fecha límite ",
          el("strong", {}, deliverable.due_date ? formatDate(deliverable.due_date) : "sin plazo")
        ),
        el(
          "span",
          {},
          "Autor ",
          el("strong", { class: "mono" }, shortId(deliverable.created_by))
        )
      ),
      el("div", { class: "row" }, ...actions),
      submissionsBox
    )
  );
}

export function renderDeliverablesPanel(ctx, contract, versions, deliverables) {
  const root = el("div", { class: "stack" });

  const canCreate =
    contract.status !== "closed" &&
    canCreateDeliverable(ctx.user, contract) &&
    versions.length > 0;

  root.appendChild(
    el(
      "div",
      { class: "row row--between" },
      el(
        "div",
        {},
        el("h2", { class: "card__title" }, "Entregables"),
        el(
          "p",
          { class: "card__hint" },
          "El Cliente decide la aceptación; el autor del envío no puede decidir."
        )
      ),
      canCreate
        ? el(
            "button",
            {
              class: "btn",
              type: "button",
              onClick: () => openCreateDeliverableModal(ctx, contract, versions),
            },
            "Nuevo entregable"
          )
        : null
    )
  );

  if (!versions.length) {
    root.appendChild(
      alertBox(
        "El contrato no tiene versiones. Cree una versión antes de definir entregables.",
        "info"
      )
    );
    return root;
  }

  if (!deliverables.length) {
    root.appendChild(
      emptyState(
        "Sin entregables",
        "Todavía no se definieron entregables para este contrato."
      )
    );
    return root;
  }

  root.appendChild(
    el(
      "div",
      {},
      ...deliverables.map((deliverable) =>
        renderDeliverableCard(ctx, contract, deliverable)
      )
    )
  );
  return root;
}
