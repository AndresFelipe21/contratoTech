/** Listado de contratos accesibles para el usuario. */

import { api, ApiError } from "../api.js";
import { alertBox, confirmDialog, emptyState, loading, pagination, statusBadge, toast } from "../components.js";
import { el } from "../dom.js";
import { contractStatusLabel, formatDateTime } from "../format.js";
import { ROLE, canCreateContract } from "../permissions.js";
import { openCreateContractModal } from "./contract_create.js";

const PAGE_SIZE = 20;

export async function renderContracts(ctx) {
  const listContainer = el("div", { class: "card" });
  let offset = 0;
  let lastPayload = null;
  let searchQuery = "";
  let statusFilter = "all";

  const searchInput = el("input", {
    class: "input",
    type: "search",
    attrs: { placeholder: "Buscar por código o título…", "aria-label": "Buscar contratos" },
    onInput: () => {
      searchQuery = searchInput.value.trim().toLowerCase();
      if (lastPayload) {
        renderList(lastPayload);
      }
    },
  });
  const statusSelect = el(
    "select",
    {
      class: "select",
      attrs: { "aria-label": "Filtrar por estado" },
      onChange: () => {
        statusFilter = statusSelect.value;
        if (lastPayload) {
          renderList(lastPayload);
        }
      },
    },
    el("option", { value: "all" }, "Todos los estados"),
    el("option", { value: "draft" }, "Borrador"),
    el("option", { value: "active" }, "Vigente"),
    el("option", { value: "closed" }, "Cerrado")
  );
  const filterBar = el(
    "div",
    { class: "grid-2" },
    searchInput,
    statusSelect
  );

  const createButton = canCreateContract(ctx.user)
    ? el(
        "button",
        {
          class: "btn",
          type: "button",
          onClick: () => openCreateContractModal(ctx),
        },
        "Nuevo contrato"
      )
    : null;

  const root = el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "page-head" },
      el(
        "div",
        { class: "page-head__text" },
        el("h1", {}, "Contratos"),
        el(
          "p",
          { class: "page-head__subtitle" },
          "Expedientes a los que tiene acceso según su rol y membresía."
        )
      ),
      createButton ? el("div", { class: "page-head__actions" }, createButton) : null
    ),
    filterBar,
    listContainer
  );

  async function load(nextOffset = offset) {
    offset = nextOffset;
    listContainer.replaceChildren(loading("Cargando contratos…"));
    try {
      const payload = await api.listContracts({ limit: PAGE_SIZE, offset });
      lastPayload = payload;
      renderList(payload);
    } catch (error) {
      listContainer.replaceChildren(
        alertBox(
          error instanceof ApiError ? error.message : "No se pudieron cargar los contratos."
        )
      );
    }
  }

  function renderList(payload) {
    const allContracts = payload.contracts || [];
    const contracts = allContracts.filter((c) => {
      if (statusFilter !== "all" && c.status !== statusFilter) {
        return false;
      }
      if (searchQuery) {
        const hay = `${c.code || ""} ${c.title || ""}`.toLowerCase();
        return hay.includes(searchQuery);
      }
      return true;
    });
    if (!contracts.length) {
      const isFiltered = Boolean(searchQuery) || statusFilter !== "all";
      listContainer.replaceChildren(
        emptyState(
          isFiltered
            ? "Sin coincidencias"
            : offset > 0
              ? "No hay más contratos"
              : "Todavía no hay contratos",
          isFiltered
            ? "Ajuste la búsqueda o el filtro de estado."
            : offset > 0
              ? "Esta página no contiene resultados."
              : "Cree el primer contrato para iniciar el expediente."
        )
      );
      return;
    }

    const rows = contracts.map((contract) =>
      el(
        "tr",
        {},
        el("td", { class: "mono" }, contract.code),
        el(
          "td",
          {},
          el("div", { class: "truncate" }, contract.title),
          el(
            "div",
            { class: "small muted" },
            `Creado ${formatDateTime(contract.created_at)}`
          )
        ),
        el(
          "td",
          {},
          statusBadge(contract.status, contractStatusLabel(contract.status))
        ),
        el(
          "td",
          {},
          contract.has_active_version
            ? `v${contract.current_version_number}`
            : el("span", { class: "muted" }, "Sin versión vigente")
        ),
        el("td", { class: "small muted" }, formatDateTime(contract.updated_at)),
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
                onClick: () => ctx.navigate(`#/contracts/${contract.id}`),
              },
              "Abrir"
            ),
            contract.status === "draft" && canCreateContract(ctx.user)
              ? el(
                  "button",
                  {
                    class: "btn btn--danger-outline btn--small",
                    type: "button",
                    onClick: async () => {
                      const confirmed = await confirmDialog({
                        title: "Eliminar borrador",
                        message: `Se eliminará definitivamente el borrador ${contract.code}. Esta acción no se puede deshacer.`,
                        confirmLabel: "Eliminar",
                        danger: true,
                      });
                      if (!confirmed) {
                        return;
                      }
                      try {
                        await api.deleteContract(contract.id);
                        toast(`Borrador ${contract.code} eliminado.`, "success");
                        await load(offset);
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
                  "Eliminar"
                )
              : null
          )
        )
      )
    );

    listContainer.replaceChildren(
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
              el("th", { attrs: { scope: "col" } }, "Código"),
              el("th", { attrs: { scope: "col" } }, "Título"),
              el("th", { attrs: { scope: "col" } }, "Estado"),
              el("th", { attrs: { scope: "col" } }, "Versión"),
              el("th", { attrs: { scope: "col" } }, "Actualizado"),
              el("th", { attrs: { scope: "col" } }, "Acciones")
            )
          ),
          el("tbody", {}, ...rows)
        )
      ),
      pagination({
        total: payload.total || 0,
        limit: PAGE_SIZE,
        offset,
        onChange: (next) => load(next),
      })
    );
  }

  await load(0);
  return root;
}
