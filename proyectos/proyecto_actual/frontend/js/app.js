/** Arranque, sesión y enrutador por hash. */

import { api, ApiError } from "./api.js";
import { alertBox, avatarInitials, loading, toast } from "./components.js";
import { byId, el } from "./dom.js";
import { roleLabel } from "./format.js";
import { clearSession, isAuthenticated, setSession, state } from "./store.js";
import { renderContractDetail } from "./views/contract_detail.js";
import { renderContracts } from "./views/contracts.js";
import { renderLegal } from "./views/legal.js";
import { renderLogin } from "./views/login.js";
import { renderUsers } from "./views/users.js";

const app = byId("app");
const topbar = byId("topbar");
const sessionAvatar = byId("session-avatar");
const sessionName = byId("session-name");
const sessionRole = byId("session-role");
const usersNav = byId("nav-users");
const logoutButton = byId("logout-button");

function currentRoute() {
  const raw = window.location.hash.replace(/^#/, "") || "/contracts";
  const parts = raw.split("/").filter(Boolean);
  if (parts[0] === "login") {
    return { name: "login" };
  }
  if (parts[0] === "users") {
    return { name: "users" };
  }
  if (parts[0] === "legal") {
    return { name: "legal" };
  }
  if (parts[0] === "contracts" && parts[1]) {
    return { name: "contract", id: decodeURIComponent(parts[1]) };
  }
  return { name: "contracts" };
}

function navigate(hash) {
  if (window.location.hash === hash) {
    render();
  } else {
    window.location.hash = hash;
  }
}

function updateShell() {
  const authenticated = isAuthenticated();
  topbar.hidden = !authenticated;
  document.body.classList.toggle("is-auth", !authenticated);
  if (!authenticated) {
    return;
  }
  if (sessionAvatar) {
    sessionAvatar.textContent = avatarInitials(state.user.display_name);
  }
  sessionName.textContent = state.user.display_name;
  sessionRole.textContent = state.user.role_label || roleLabel(state.user.role);
  usersNav.hidden = state.user.role !== "AC-01";

  const route = currentRoute();
  const active =
    route.name === "users" ? "users" : route.name === "legal" ? "legal" : "contracts";
  document.querySelectorAll("[data-nav]").forEach((link) => {
    link.classList.toggle("is-active", link.dataset.nav === active);
    if (link.dataset.nav === active) {
      link.setAttribute("aria-current", "page");
    } else {
      link.removeAttribute("aria-current");
    }
  });
}

async function render() {
  updateShell();
  const route = currentRoute();

  if (!isAuthenticated()) {
    if (route.name !== "login") {
      window.location.hash = "#/login";
      return;
    }
    document.title = "Iniciar sesión · ContratoTech";
    app.replaceChildren(
      renderLogin({
        onSuccess: (payload) => {
          setSession(payload);
          toast(`Sesión iniciada como ${payload.user.display_name}.`, "success");
          navigate("#/contracts");
        },
      })
    );
    return;
  }

  if (route.name === "login") {
    window.location.hash = "#/contracts";
    return;
  }

  const ctx = {
    user: state.user,
    navigate,
    rerender: render,
  };

  app.replaceChildren(loading());
  try {
    let view;
    if (route.name === "users") {
      document.title = "Usuarios · ContratoTech";
      view = await renderUsers(ctx);
    } else if (route.name === "legal") {
      document.title = "Centro Legal y PQRS · ContratoTech";
      view = await renderLegal(ctx);
    } else if (route.name === "contract") {
      document.title = "Contrato · ContratoTech";
      view = await renderContractDetail(ctx, route.id);
    } else {
      document.title = "Contratos · ContratoTech";
      view = await renderContracts(ctx);
    }
    app.replaceChildren(view);
  } catch (error) {
    if (error instanceof ApiError && error.status === 401) {
      clearSession();
      navigate("#/login");
      return;
    }
    app.replaceChildren(
      el(
        "div",
        { class: "stack" },
        alertBox(
          error instanceof ApiError
            ? error.message
            : "No se pudo cargar la vista solicitada."
        ),
        el("a", { class: "btn btn--secondary", href: "#/contracts" }, "Volver a contratos")
      )
    );
  }
}

logoutButton.addEventListener("click", async () => {
  logoutButton.disabled = true;
  try {
    await api.logout();
  } catch {
    // La sesión local se descarta aunque el servidor no responda.
  } finally {
    clearSession();
    logoutButton.disabled = false;
    toast("Sesión cerrada.", "success");
    navigate("#/login");
  }
});

window.addEventListener("hashchange", render);
window.addEventListener("contratotech:session-expired", () => {
  if (!isAuthenticated()) {
    return;
  }
  clearSession();
  toast("La sesión expiró. Vuelva a iniciar sesión.", "warn");
  navigate("#/login");
});

async function boot() {
  try {
    const payload = await api.me();
    setSession(payload);
  } catch {
    clearSession();
  }
  await render();
}

boot();
