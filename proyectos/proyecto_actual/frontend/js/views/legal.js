/** Vista de Centro Legal, Habeas Data, PQRS y Verificacion de Bitacora. */

import { api, ApiError } from "../api.js";
import { alertBox, emptyState, field, statusBadge, toast } from "../components.js";
import { el } from "../dom.js";
import { formatDateTime } from "../format.js";

const PQRS_CATEGORIES = [
  ["peticion", "Petición general"],
  ["queja", "Queja"],
  ["reclamo_garantia", "Reclamo de garantía (Ley 1480)"],
  ["retracto", "Derecho de retracto (Ley 1480 / 2439)"],
  ["reversion_pago", "Reversión de pago (Decreto 587/2016)"],
  ["habeas_data", "Habeas Data (Ley 1581 de 2012)"],
  ["propiedad_intelectual", "Propiedad intelectual / marcas"],
];

const PQRS_STATUS_LABELS = {
  radicada: "Radicada",
  en_tramite: "En trámite",
  resuelta: "Resuelta",
  cerrada: "Cerrada",
};

export async function renderLegal(ctx) {
  const [noticesPayload, pqrsPayload] = await Promise.all([
    api.legalNotices(),
    api.listPqrs({ limit: 50 }),
  ]);
  const notices = noticesPayload.notices || {};
  const tickets = pqrsPayload.pqrs || [];

  // 1. Habeas Data (Const. Art. 15, Ley 1581)
  const nameInput = el("input", {
    class: "input",
    type: "text",
    value: ctx.user.display_name,
    attrs: { minlength: 2, maxlength: 120, required: true },
  });
  const profileMsg = el("div");
  const profileForm = el(
    "form",
    { class: "form" },
    field("Nombre visible (rectificación de datos)", nameInput, { required: true }),
    profileMsg,
    el(
      "div",
      { class: "row" },
      el("button", { class: "btn", type: "submit" }, "Actualizar mis datos"),
      el(
        "button",
        {
          class: "btn btn--secondary",
          type: "button",
          onClick: async () => {
            try {
              const exported = await api.exportMyData();
              const blob = new Blob([JSON.stringify(exported, null, 2)], {
                type: "application/json;charset=utf-8",
              });
              const url = URL.createObjectURL(blob);
              const link = document.createElement("a");
              link.href = url;
              link.download = `mis_datos_${ctx.user.id.slice(0, 8)}.json`;
              document.body.appendChild(link);
              link.click();
              link.remove();
              URL.revokeObjectURL(url);
              toast("Datos personales exportados.", "success");
            } catch (error) {
              toast(
                error instanceof ApiError ? error.message : "No se pudieron exportar los datos.",
                "error"
              );
            }
          },
        },
        "Exportar mis datos (JSON)"
      )
    )
  );
  profileForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    profileMsg.replaceChildren();
    try {
      const result = await api.updateProfile({ display_name: nameInput.value.trim() });
      ctx.user.display_name = result.user.display_name;
      toast("Datos personales actualizados.", "success");
      await ctx.rerender();
    } catch (error) {
      profileMsg.appendChild(
        alertBox(error instanceof ApiError ? error.message : "No se pudo actualizar.")
      );
    }
  });

  // 2. Canal PQRS (Ley 1480 Arts. 49-50, Ley 2439/2024 Art. 4)
  const categorySelect = el(
    "select",
    { class: "select" },
    ...PQRS_CATEGORIES.map(([value, label]) => el("option", { value }, label))
  );
  const subjectInput = el("input", {
    class: "input",
    type: "text",
    attrs: { minlength: 5, maxlength: 200, required: true },
  });
  const descriptionInput = el("textarea", {
    class: "textarea",
    attrs: { rows: "3", minlength: 10, maxlength: 4000, required: true },
  });
  const pqrsError = el("div");
  const pqrsForm = el(
    "form",
    { class: "form" },
    field("Categoría", categorySelect, { required: true }),
    field("Asunto", subjectInput, { required: true }),
    field("Descripción detallada", descriptionInput, { required: true }),
    pqrsError,
    el("button", { class: "btn", type: "submit" }, "Radicar PQRS")
  );
  pqrsForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    pqrsError.replaceChildren();
    try {
      const res = await api.createPqrs({
        category: categorySelect.value,
        subject: subjectInput.value.trim(),
        description: descriptionInput.value.trim(),
      });
      toast(`PQRS radicada: ${res.pqrs.radicado}`, "success");
      await ctx.rerender();
    } catch (error) {
      pqrsError.appendChild(
        alertBox(error instanceof ApiError ? error.message : "No se pudo radicar la PQRS.")
      );
    }
  });

  const pqrsList = tickets.length
    ? el(
        "div",
        { class: "stack" },
        ...tickets.map((ticket) => {
          const isAdmin = ctx.user.role === "AC-01";
          const responseBox = el("div", { class: "small muted" });
          if (ticket.response_text) {
            responseBox.textContent = `Respuesta: ${ticket.response_text}`;
          }
          const adminControls =
            isAdmin && ticket.status !== "cerrada"
              ? (() => {
                  const statusSel = el(
                    "select",
                    { class: "select" },
                    el("option", { value: "en_tramite", selected: ticket.status === "en_tramite" }, "En trámite"),
                    el("option", { value: "resuelta", selected: ticket.status === "resuelta" }, "Resuelta"),
                    el("option", { value: "cerrada", selected: ticket.status === "cerrada" }, "Cerrada")
                  );
                  const respInput = el("input", {
                    class: "input",
                    type: "text",
                    value: ticket.response_text || "",
                    attrs: { placeholder: "Respuesta oficial..." },
                  });
                  const btn = el(
                    "button",
                    {
                      class: "btn btn--secondary btn--small",
                      type: "button",
                      onClick: async () => {
                        try {
                          await api.respondPqrs(ticket.id, {
                            status: statusSel.value,
                            response_text: respInput.value.trim() || undefined,
                          });
                          toast(`PQRS ${ticket.radicado} actualizada.`, "success");
                          await ctx.rerender();
                        } catch (error) {
                          toast(
                            error instanceof ApiError ? error.message : "Error al responder.",
                            "error"
                          );
                        }
                      },
                    },
                    "Guardar gestión"
                  );
                  return el("div", { class: "row" }, statusSel, respInput, btn);
                })()
              : null;
          return el(
            "div",
            { class: "section-block" },
            el(
              "div",
              { class: "row row--between" },
              el("strong", { class: "mono" }, ticket.radicado),
              statusBadge(ticket.status, PQRS_STATUS_LABELS[ticket.status] || ticket.status)
            ),
            el("div", {}, el("strong", {}, ticket.subject)),
            el("p", { class: "small" }, ticket.description),
            el(
              "div",
              { class: "small muted" },
              `Categoría: ${ticket.category} · Radicada: ${formatDateTime(ticket.created_at)}`
            ),
            ticket.response_text ? responseBox : null,
            adminControls
          );
        })
      )
    : emptyState("Sin PQRS registradas", "Aún no ha radicado peticiones, quejas o reclamos.");

  // 3. Verificación de bitácora (AC-01 / AC-04)
  const auditBox = el("div", { class: "stack" });
  const canVerifyAudit = ctx.user.role === "AC-01" || ctx.user.role === "AC-04";
  const auditCard = canVerifyAudit
    ? el(
        "section",
        { class: "card" },
        el(
          "div",
          { class: "card__head" },
          el("h2", { class: "card__title" }, "Integridad de bitácora (Ley 527 / Ley 1273)")
        ),
        el(
          "div",
          { class: "card__body stack" },
          el(
            "button",
            {
              class: "btn btn--secondary",
              type: "button",
              onClick: async () => {
                auditBox.replaceChildren();
                try {
                  const res = await api.verifyAudit();
                  auditBox.appendChild(
                    alertBox(
                      res.valid
                        ? `Cadena íntegra: ${res.entries_checked} registros verificados.`
                        : "Alerta: se detectó inconsistencia en la cadena de bitácora.",
                      res.valid ? "success" : "error"
                    )
                  );
                } catch (error) {
                  auditBox.appendChild(
                    alertBox(error instanceof ApiError ? error.message : "No se pudo verificar.")
                  );
                }
              },
            },
            "Verificar cadena de hashes"
          ),
          auditBox
        )
      )
    : null;

  // 4. Avisos legales
  const noticeBlocks = Object.entries(notices)
    .filter(([, value]) => value && typeof value === "object" && value.title)
    .map(([, section]) =>
      el(
        "div",
        { class: "section-block" },
        el("h3", { class: "card__title" }, section.title),
        el("p", { class: "small" }, section.summary),
        section.ai_and_sensitive_data
          ? el("p", { class: "small muted" }, section.ai_and_sensitive_data)
          : null,
        el("p", { class: "small muted" }, `Normas: ${(section.norms || []).join(" · ")}`)
      )
    );

  return el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "page-head" },
      el("h1", {}, "Centro Legal, Habeas Data y PQRS")
    ),
    el(
      "section",
      { class: "card" },
      el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Mis datos personales (Habeas Data)")),
      el("div", { class: "card__body" }, profileForm)
    ),
    el(
      "section",
      { class: "card" },
      el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Canal de atención PQRS")),
      el("div", { class: "card__body stack" }, pqrsForm, pqrsList)
    ),
    auditCard,
    el(
      "section",
      { class: "card" },
      el("div", { class: "card__head" }, el("h2", { class: "card__title" }, "Marco normativo y avisos legales")),
      el("div", { class: "card__body stack" }, ...noticeBlocks)
    )
  );
}
