/** Administración de usuarios (solo AC-01). */

import { api, ApiError } from "../api.js";
import {
  alertBox,
  emptyState,
  field,
  loading,
  openModal,
  pagination,
  statusBadge,
  toast,
} from "../components.js";
import { el } from "../dom.js";
import { formatDateTime, roleLabel } from "../format.js";

const PAGE_SIZE = 20;
const ROLES = ["AC-01", "AC-02", "AC-03", "AC-04"];

function roleSelect(value, disabled = false) {
  return el(
    "select",
    { class: "select", disabled },
    ...ROLES.map((role) =>
      el("option", { value: role, selected: role === value }, `${role} · ${roleLabel(role)}`)
    )
  );
}

function openCreateUserModal(ctx) {
  const email = el("input", {
    class: "input",
    type: "email",
    attrs: { maxlength: "254", autocomplete: "off", required: true },
  });
  const displayName = el("input", {
    class: "input",
    type: "text",
    attrs: { maxlength: "120", autocomplete: "off", required: true },
  });
  const password = el("input", {
    class: "input",
    type: "password",
    attrs: { maxlength: "256", autocomplete: "new-password", required: true },
  });
  const role = roleSelect("AC-02");
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: "Nuevo usuario",
    body: el(
      "form",
      { class: "form" },
      field("Correo electrónico", email, { required: true }),
      field("Nombre visible", displayName, {
        required: true,
        hint: "Entre 2 y 120 caracteres.",
      }),
      field("Contraseña inicial", password, {
        required: true,
        hint: "Mínimo 12 caracteres. Se recomienda una frase larga.",
      }),
      field("Rol", role, { required: true }),
      el(
        "p",
        { class: "small muted" },
        "El usuario deberá cambiar la contraseña por un canal seguro fuera del sistema."
      ),
      errorBox
    ),
    actions: [
      { label: "Cancelar", variant: "secondary", onClick: (close) => close() },
      {
        label: "Crear usuario",
        onClick: async () => {
          if (submitting) {
            return;
          }
          errorBox.replaceChildren();
          if (!email.value.trim() || !displayName.value.trim() || !password.value) {
            errorBox.appendChild(alertBox("Complete correo, nombre y contraseña."));
            return;
          }
          submitting = true;
          try {
            await api.createUser({
              email: email.value.trim(),
              display_name: displayName.value.trim(),
              password: password.value,
              role: role.value,
            });
            toast("Usuario creado.", "success");
            modal.close();
            await ctx.rerender();
          } catch (error) {
            errorBox.appendChild(
              alertBox(
                error instanceof ApiError ? error.message : "No se pudo crear el usuario."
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

function openEditUserModal(ctx, user) {
  const isSelf = user.id === ctx.user.id;
  const role = roleSelect(user.role, isSelf);
  const status = el(
    "select",
    { class: "select", disabled: isSelf },
    el("option", { value: "active", selected: user.status === "active" }, "Activo"),
    el("option", { value: "disabled", selected: user.status === "disabled" }, "Deshabilitado")
  );
  const errorBox = el("div");
  let submitting = false;

  const modal = openModal({
    title: `Editar usuario · ${user.display_name}`,
    body: el(
      "form",
      { class: "form" },
      el(
        "dl",
        { class: "dl" },
        el("dt", {}, "Correo"),
        el("dd", {}, user.email),
        el("dt", {}, "Creado"),
        el("dd", {}, formatDateTime(user.created_at))
      ),
      isSelf
        ? alertBox(
            "No puede cambiar su propio rol ni estado (protección de último administrador y autoasignación).",
            "info"
          )
        : null,
      field("Rol", role, { required: true }),
      field("Estado", status, { required: true }),
      el(
        "p",
        { class: "small muted" },
        "Cambiar el rol o el estado revoca todas las sesiones del usuario."
      ),
      errorBox
    ),
    actions: [
      { label: "Cerrar", variant: "secondary", onClick: (close) => close() },
      isSelf
        ? null
        : {
            label: "Guardar cambios",
            onClick: async () => {
              if (submitting) {
                return;
              }
              errorBox.replaceChildren();
              submitting = true;
              try {
                await api.updateUser(user.id, {
                  role: role.value,
                  status: status.value,
                });
                toast("Usuario actualizado.", "success");
                modal.close();
                await ctx.rerender();
              } catch (error) {
                errorBox.appendChild(
                  alertBox(
                    error instanceof ApiError
                      ? error.message
                      : "No se pudo actualizar el usuario."
                  )
                );
              } finally {
                submitting = false;
              }
            },
          },
    ].filter(Boolean),
  });
}

export async function renderUsers(ctx) {
  if (ctx.user.role !== "AC-01") {
    return el(
      "div",
      { class: "stack" },
      alertBox("Solo el Administrador puede gestionar usuarios."),
      el("a", { class: "btn btn--secondary", href: "#/contracts" }, "Volver a contratos")
    );
  }

  const container = el("div", { class: "card" });
  let offset = 0;

  const root = el(
    "div",
    { class: "stack" },
    el(
      "div",
      { class: "page-head" },
      el(
        "div",
        { class: "page-head__text" },
        el("h1", {}, "Usuarios"),
        el(
          "p",
          { class: "page-head__subtitle" },
          "Alta y cambios de rol o estado. Los cambios revocan las sesiones del usuario."
        )
      ),
      el(
        "div",
        { class: "page-head__actions" },
        el(
          "button",
          {
            class: "btn",
            type: "button",
            onClick: () => openCreateUserModal(ctx),
          },
          "Nuevo usuario"
        )
      )
    ),
    container
  );

  async function load(nextOffset = offset) {
    offset = nextOffset;
    container.replaceChildren(loading("Cargando usuarios…"));
    try {
      const payload = await api.listUsers({ limit: PAGE_SIZE, offset });
      renderList(payload);
    } catch (error) {
      container.replaceChildren(
        alertBox(
          error instanceof ApiError ? error.message : "No se pudieron cargar los usuarios."
        )
      );
    }
  }

  function renderList(payload) {
    const users = payload.users || [];
    if (!users.length) {
      container.replaceChildren(emptyState("Sin usuarios", "No hay usuarios en esta página."));
      return;
    }
    container.replaceChildren(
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
              el("th", { attrs: { scope: "col" } }, "Nombre"),
              el("th", { attrs: { scope: "col" } }, "Correo"),
              el("th", { attrs: { scope: "col" } }, "Rol"),
              el("th", { attrs: { scope: "col" } }, "Estado"),
              el("th", { attrs: { scope: "col" } }, "Alta"),
              el("th", { attrs: { scope: "col" } }, "Acciones")
            )
          ),
          el(
            "tbody",
            {},
            ...users.map((user) =>
              el(
                "tr",
                {},
                el(
                  "td",
                  {},
                  user.display_name,
                  user.id === ctx.user.id
                    ? el("div", { class: "small muted" }, "Su cuenta")
                    : null
                ),
                el("td", {}, user.email),
                el("td", {}, `${user.role} · ${user.role_label || roleLabel(user.role)}`),
                el(
                  "td",
                  {},
                  statusBadge(
                    user.status === "active" ? "active" : "closed",
                    user.status === "active" ? "Activo" : "Deshabilitado"
                  )
                ),
                el("td", { class: "small muted" }, formatDateTime(user.created_at)),
                el(
                  "td",
                  {},
                  el(
                    "button",
                    {
                      class: "btn btn--secondary btn--small",
                      type: "button",
                      onClick: () => openEditUserModal(ctx, user),
                    },
                    "Editar"
                  )
                )
              )
            )
          )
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
