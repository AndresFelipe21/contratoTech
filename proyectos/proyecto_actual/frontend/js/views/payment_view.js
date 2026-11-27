/** Panel y modales del modulo 5: pagos contractuales, anticipos y cuotas. */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  confirmDialog,
  emptyState,
  field,
  openModal,
  statusBadge,
  toast,
} from "../components.js";
import { el } from "../dom.js";
import {
  formatDate,
  formatDateTime,
  formatMoney,
  installmentKindLabel,
  installmentStatusLabel,
  paymentMethodLabel,
  shortId,
} from "../format.js";
import {
  canConfirmPayment,
  canManagePayments,
  canReportPayment,
} from "../permissions.js";

function openPlanModal(ctx, contract, plan) {
  const currency = el(
    "select",
    { class: "select" },
    el("option", { value: "COP", selected: !plan || plan.currency === "COP" }, "COP · Peso colombiano"),
    el("option", { value: "USD", selected: plan?.currency === "USD" }, "USD · Dólar estadounidense")
  );
  const totalAmount = el("input", {
    class: "input",
    type: "number",
    value: plan ? plan.total_amount : "",
    attrs: { min: "0.01", step: "0.01", required: true, placeholder: "Ej. 5000000.00" },
  });
  const paymentTerms = el("textarea", {
    class: "textarea",
    attrs: {
      rows: "4",
      minlength: "5",
      maxlength: "2000",
      required: true,
      placeholder: "Ej. 30% de anticipo al iniciar, 40% contra entrega v1 y 30% a la aceptación final.",
    },
  });
  paymentTerms.value = plan ? plan.payment_terms : "";

  const errorBox = el("div");
  let submitting = false;

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    field("Moneda", currency, { required: true }),
    field("Valor contractual total", totalAmount, {
      required: true,
      hint: "Monto total pactado (máximo 2 decimales).",
    }),
    field("Condiciones de pago", paymentTerms, {
      required: true,
      hint: "Entre 5 y 2 000 caracteres.",
    }),
    errorBox
  );

  const modal = openModal({
    title: plan ? "Editar plan de pagos" : "Configurar valor y condiciones de pago",
    body: form,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Guardar plan",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!totalAmount.value.trim() || !paymentTerms.value.trim()) {
            errorBox.appendChild(
              alertBox("Indique el valor contractual y las condiciones de pago.")
            );
            return;
          }
          submitting = true;
          try {
            await api.savePaymentPlan(contract.id, {
              currency: currency.value,
              total_amount: totalAmount.value.trim(),
              payment_terms: paymentTerms.value.trim(),
            });
            toast("Plan de pagos guardado.", "success");
            modal.close();
            ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo guardar el plan de pagos."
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

function openInstallmentModal(ctx, contract, deliverables, plan, existing = null) {
  const isEdit = Boolean(existing);
  const kind = el(
    "select",
    { class: "select" },
    el("option", { value: "advance", selected: existing?.kind === "advance" }, "Anticipo"),
    el("option", { value: "installment", selected: !existing || existing.kind === "installment" }, "Cuota")
  );
  const title = el("input", {
    class: "input",
    type: "text",
    value: existing ? existing.title : "",
    attrs: { minlength: "3", maxlength: "200", required: true, placeholder: "Ej. Anticipo inicial 30%" },
  });
  const amount = el("input", {
    class: "input",
    type: "number",
    value: existing ? existing.amount : "",
    attrs: { min: "0.01", step: "0.01", required: true },
  });
  const dueDate = el("input", {
    class: "input",
    type: "date",
    value: existing?.due_date || "",
  });
  const deliverableSelect = el(
    "select",
    { class: "select" },
    el("option", { value: "" }, "Sin entregable asociado"),
    ...deliverables.map((item) =>
      el(
        "option",
        { value: item.id, selected: existing?.deliverable_id === item.id },
        `${item.title} (v${item.contract_version_number})`
      )
    )
  );

  const errorBox = el("div");
  let submitting = false;

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    field("Tipo", kind, { required: true }),
    field("Concepto", title, { required: true, hint: "Entre 3 y 200 caracteres." }),
    field(`Monto (${plan.currency})`, amount, { required: true }),
    field("Fecha límite de pago (opcional)", dueDate),
    field("Entregable vinculado (opcional)", deliverableSelect),
    errorBox
  );

  const modal = openModal({
    title: isEdit ? `Editar ${installmentKindLabel(existing.kind).toLowerCase()}` : "Agregar anticipo o cuota",
    body: form,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: isEdit ? "Guardar cambios" : "Agregar",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!title.value.trim() || !amount.value.trim()) {
            errorBox.appendChild(alertBox("Indique el concepto y el monto."));
            return;
          }
          const payload = {
            kind: kind.value,
            title: title.value.trim(),
            amount: amount.value.trim(),
            due_date: dueDate.value || null,
            deliverable_id: deliverableSelect.value || null,
          };
          submitting = true;
          try {
            if (isEdit) {
              await api.updateInstallment(contract.id, existing.id, payload);
              toast("Pago programado actualizado.", "success");
            } else {
              await api.createInstallment(contract.id, payload);
              toast("Anticipo o cuota registrado.", "success");
            }
            modal.close();
            ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo guardar el registro de pago."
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

function openReportModal(ctx, contract, installment, currency) {
  const reference = el("input", {
    class: "input",
    type: "text",
    attrs: { minlength: "2", maxlength: "120", required: true, placeholder: "Ej. TRF-2026-00941" },
  });
  const method = el(
    "select",
    { class: "select" },
    el("option", { value: "transfer" }, "Transferencia bancaria"),
    el("option", { value: "pse" }, "PSE"),
    el("option", { value: "card" }, "Tarjeta"),
    el("option", { value: "cash" }, "Efectivo"),
    el("option", { value: "other" }, "Otro")
  );
  const paidAtDate = el("input", {
    class: "input",
    type: "date",
    value: new Date().toISOString().slice(0, 10),
    attrs: { required: true },
  });
  const note = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", maxlength: "1000", placeholder: "Observación opcional sobre el comprobante..." },
  });

  const errorBox = el("div");
  let submitting = false;

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    el(
      "p",
      { class: "small muted" },
      `${installmentKindLabel(installment.kind)} #${installment.installment_number} · ${installment.title} (${formatMoney(installment.amount_cents, currency, { fromCents: true })})`
    ),
    field("Referencia o n.º de comprobante", reference, { required: true }),
    field("Medio de pago", method, { required: true }),
    field("Fecha del pago", paidAtDate, { required: true }),
    field("Nota adicional (opcional)", note),
    errorBox
  );

  const modal = openModal({
    title: "Reportar pago realizado",
    body: form,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Reportar pago",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!reference.value.trim() || !paidAtDate.value) {
            errorBox.appendChild(
              alertBox("La referencia del comprobante y la fecha de pago son obligatorias.")
            );
            return;
          }
          submitting = true;
          try {
            await api.reportInstallment(contract.id, installment.id, {
              payment_reference: reference.value.trim(),
              payment_method: method.value,
              paid_at_date: paidAtDate.value,
              note: note.value.trim() || null,
            });
            toast("Pago reportado; pendiente de confirmación de recepción.", "success");
            modal.close();
            ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError ? error.message : "No se pudo reportar el pago."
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

function openConfirmModal(ctx, contract, installment, currency) {
  const action = el(
    "select",
    { class: "select" },
    el("option", { value: "confirm" }, "Confirmar recepción del pago"),
    el("option", { value: "reject" }, "Rechazar comprobante (devolver a pendiente)")
  );
  const note = el("textarea", {
    class: "textarea",
    attrs: {
      rows: "3",
      maxlength: "1000",
      placeholder: "Nota de confirmación (opcional) o motivo del rechazo (obligatorio al rechazar)...",
    },
  });

  const errorBox = el("div");
  let submitting = false;

  const form = el(
    "form",
    { class: "form", attrs: { novalidate: true } },
    el(
      "div",
      { class: "section-block" },
      el("strong", {}, `${installment.title} · ${formatMoney(installment.amount_cents, currency, { fromCents: true })}`),
      el(
        "div",
        { class: "small muted" },
        `Referencia: ${installment.payment_reference || "—"} · Medio: ${paymentMethodLabel(installment.payment_method)} · Fecha: ${formatDate(installment.paid_at_date)}`
      ),
      installment.report_note ? el("p", { class: "pre-wrap small" }, installment.report_note) : null
    ),
    field("Decisión", action, { required: true }),
    field("Observaciones / motivo", note),
    errorBox
  );

  const modal = openModal({
    title: "Verificar recepción de pago",
    body: form,
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Registrar verificación",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (action.value === "reject" && note.value.trim().length < 5) {
            errorBox.appendChild(
              alertBox("Indique el motivo del rechazo (mínimo 5 caracteres).")
            );
            return;
          }
          submitting = true;
          try {
            await api.confirmInstallment(contract.id, installment.id, {
              action: action.value,
              note: note.value.trim() || null,
            });
            toast(
              action.value === "confirm"
                ? "Recepción de pago confirmada."
                : "Comprobante rechazado; la cuota volvió a pendiente.",
              "success"
            );
            modal.close();
            ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError
                  ? error.message
                  : "No se pudo verificar el pago."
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

export function renderPaymentsPanel(ctx, contract, deliverables, paymentData) {
  const plan = paymentData?.plan || null;
  const installments = paymentData?.installments || [];
  const summary = paymentData?.summary || null;
  const currency = plan?.currency || "COP";
  const isClosed = contract.status === "closed";
  const canManage = !isClosed && canManagePayments(ctx.user, contract);
  const deliverableMap = new Map(deliverables.map((d) => [d.id, d.title]));

  let activeFilter = "all";
  const listHost = el("div", { class: "stack" });

  const headerActions = [];
  if (canManage) {
    headerActions.push(
      el(
        "button",
        {
          class: "btn btn--secondary",
          type: "button",
          onClick: () => openPlanModal(ctx, contract, plan),
        },
        plan ? "Editar plan y condiciones" : "Configurar valor y condiciones"
      )
    );
    if (plan) {
      headerActions.push(
        el(
          "button",
          {
            class: "btn",
            type: "button",
            onClick: () => openInstallmentModal(ctx, contract, deliverables, plan),
          },
          "Agregar anticipo o cuota"
        )
      );
    }
  }

  function renderInstallments() {
    const filtered = installments.filter((item) => {
      if (activeFilter === "pending") return item.status === "pending";
      if (activeFilter === "overdue") return item.overdue;
      if (activeFilter === "reported") return item.status === "reported";
      if (activeFilter === "confirmed") return item.status === "confirmed";
      return true;
    });

    if (!filtered.length) {
      listHost.replaceChildren(
        emptyState(
          installments.length
            ? "No hay pagos en esta categoría de seguimiento."
            : "Aún no se han programado anticipos ni cuotas.",
          plan
            ? "Agregue anticipos o cuotas para distribuir el valor contractual."
            : "Configure primero el valor contractual y las condiciones de pago."
        )
      );
      return;
    }

    listHost.replaceChildren(
      ...filtered.map((item) => {
        const actions = [];
        if (canManage && item.status === "pending") {
          actions.push(
            el(
              "button",
              {
                class: "btn btn--small btn--secondary",
                type: "button",
                onClick: () =>
                  openInstallmentModal(ctx, contract, deliverables, plan, item),
              },
              "Editar"
            ),
            el(
              "button",
              {
                class: "btn btn--small btn--danger-outline",
                type: "button",
                onClick: () => {
                  confirmDialog({
                    title: "Eliminar cuota",
                    message: `Se eliminará "${item.title}". Esta acción no se puede deshacer.`,
                    confirmLabel: "Eliminar",
                    danger: true,
                    onConfirm: async () => {
                      try {
                        await api.deleteInstallment(contract.id, item.id);
                        toast("Cuota eliminada.", "success");
                        ctx.rerender();
                      } catch (error) {
                        toast(
                          error instanceof ApiError
                            ? error.message
                            : "No se pudo eliminar la cuota.",
                          "error"
                        );
                      }
                    },
                  });
                },
              },
              "Eliminar"
            )
          );
        }
        if (!isClosed && item.status === "pending" && canReportPayment(ctx.user, contract)) {
          actions.push(
            el(
              "button",
              {
                class: "btn btn--small",
                type: "button",
                onClick: () => openReportModal(ctx, contract, item, currency),
              },
              "Reportar pago"
            )
          );
        }
        if (
          !isClosed &&
          item.status === "reported" &&
          canConfirmPayment(ctx.user, contract, item)
        ) {
          actions.push(
            el(
              "button",
              {
                class: "btn btn--small",
                type: "button",
                onClick: () => openConfirmModal(ctx, contract, item, currency),
              },
              "Verificar recepción"
            )
          );
        }

        const badgeClass =
          item.status === "confirmed"
            ? "accepted"
            : item.status === "reported"
              ? "submitted"
              : item.overdue
                ? "rejected"
                : "pending";

        return el(
          "div",
          { class: "section-block stack" },
          el(
            "div",
            { class: "row row--between" },
            el(
              "div",
              {},
              el(
                "strong",
                {},
                `${item.installment_number}. ${installmentKindLabel(item.kind)}: ${item.title}`
              ),
              el(
                "div",
                { class: "small muted" },
                `Monto: ${formatMoney(item.amount_cents, currency, { fromCents: true })}` +
                  (item.due_date ? ` · Vence: ${formatDate(item.due_date)}` : "") +
                  (item.deliverable_id
                    ? ` · Entregable: ${deliverableMap.get(item.deliverable_id) || shortId(item.deliverable_id)}`
                    : "")
              )
            ),
            el(
              "div",
              { class: "row" },
              item.overdue ? statusBadge("rejected", "Vencido") : null,
              statusBadge(badgeClass, installmentStatusLabel(item.status))
            )
          ),
          item.status !== "pending"
            ? el(
                "div",
                { class: "small muted" },
                `Comprobante: ${item.payment_reference || "—"} (${paymentMethodLabel(item.payment_method)}) · Pagado el ${formatDate(item.paid_at_date)} · Reportado por ${shortId(item.reported_by)}`
              )
            : null,
          item.status === "confirmed"
            ? el(
                "div",
                { class: "small muted" },
                `Confirmado el ${formatDateTime(item.confirmed_at)} por ${shortId(item.confirmed_by)}` +
                  (item.confirmation_note ? ` · "${item.confirmation_note}"` : "")
              )
            : null,
          item.status === "pending" && item.last_rejection_reason
            ? alertBox(
                `Último comprobante rechazado (${formatDateTime(item.last_rejected_at)}): ${item.last_rejection_reason}`,
                "warn"
              )
            : null,
          actions.length ? el("div", { class: "row" }, ...actions) : null
        );
      })
    );
  }

  const filterButtons = [
    { id: "all", label: `Todos (${installments.length})` },
    { id: "pending", label: `Pendientes (${summary?.pending_count || 0})` },
    { id: "overdue", label: `Vencidos (${summary?.overdue_count || 0})` },
    { id: "reported", label: `Por confirmar (${summary?.reported_count || 0})` },
    { id: "confirmed", label: `Confirmados (${summary?.confirmed_count || 0})` },
  ].map((btn) =>
    el(
      "button",
      {
        class: btn.id === activeFilter ? "btn btn--small" : "btn btn--small btn--secondary",
        type: "button",
        onClick: (event) => {
          activeFilter = btn.id;
          event.currentTarget.parentElement.querySelectorAll("button").forEach((node) => {
            node.className = "btn btn--small btn--secondary";
          });
          event.currentTarget.className = "btn btn--small";
          renderInstallments();
        },
      },
      btn.label
    )
  );

  renderInstallments();

  return el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "row row--between" },
      el(
        "div",
        {},
        el("h3", { class: "card__title" }, "Seguimiento de pagos contractuales"),
        el(
          "p",
          { class: "small muted" },
          "Registro documental de valores, anticipos, cuotas y confirmaciones entre las partes (sin intermediación financiera)."
        )
      ),
      headerActions.length ? el("div", { class: "row" }, ...headerActions) : null
    ),
    plan
      ? el(
          "div",
          { class: "section-block stack" },
          el(
            "dl",
            { class: "dl" },
            el("dt", {}, "Valor contractual"),
            el("dd", {}, formatMoney(plan.total_amount_cents, currency, { fromCents: true })),
            el("dt", {}, "Total programado"),
            el(
              "dd",
              {},
              `${formatMoney(summary.scheduled_cents, currency, { fromCents: true })} (por asignar: ${formatMoney(summary.unallocated_cents, currency, { fromCents: true })})`
            ),
            el("dt", {}, "Pagado confirmado"),
            el("dd", {}, formatMoney(summary.confirmed_cents, currency, { fromCents: true })),
            el("dt", {}, "Saldo pendiente"),
            el(
              "dd",
              {},
              `${formatMoney(summary.balance_cents, currency, { fromCents: true })}` +
                (summary.reported_cents > 0
                  ? ` (incluye ${formatMoney(summary.reported_cents, currency, { fromCents: true })} por confirmar)`
                  : "")
            ),
            el("dt", {}, "Condiciones de pago"),
            el("dd", { class: "pre-wrap" }, plan.payment_terms)
          )
        )
      : alertBox(
          "Aún no se ha definido el valor contractual ni las condiciones de pago para este contrato.",
          "warn"
        ),
    el("div", { class: "row" }, ...filterButtons),
    listHost
  );
}
