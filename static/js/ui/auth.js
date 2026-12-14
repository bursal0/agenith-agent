// Login / register screen.
import { api } from "../api.js";
import { t } from "../i18n.js";
import { $, $$ } from "./dom.js";

let mode = "login";
let onSuccess = () => {};

const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function setFieldError(name, message) {
  const input = $(`#auth-${name}`);
  const error = $(`#auth-${name}-error`);
  error.textContent = message || "";
  error.hidden = !message;
  input.setAttribute("aria-invalid", message ? "true" : "false");
}

function setFormError(message) {
  const el = $("#auth-error");
  el.textContent = message || "";
  el.hidden = !message;
}

function setMode(next, { focus = false } = {}) {
  mode = next;
  $$(".tabs .tab").forEach((tab) => {
    const active = tab.dataset.mode === mode;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    if (active && focus) tab.focus();
  });
  const form = $("#auth-form");
  form.setAttribute("aria-labelledby", mode === "login" ? "tab-login" : "tab-register");
  $("#auth-password").autocomplete = mode === "login" ? "current-password" : "new-password";
  $("#auth-password-hint").hidden = mode !== "register";
  $("#auth-submit").textContent = t(mode === "login" ? "auth.submitLogin" : "auth.submitRegister");
  setFieldError("email", "");
  setFieldError("password", "");
  setFormError("");
}

function validate(email, password) {
  let ok = true;
  if (!EMAIL.test(email)) {
    setFieldError("email", t("auth.emailInvalid"));
    ok = false;
  } else setFieldError("email", "");
  if (mode === "register" ? password.length < 12 : !password) {
    setFieldError("password", t(mode === "register" ? "auth.passwordShort" : "auth.passwordRequired"));
    ok = false;
  } else setFieldError("password", "");
  return ok;
}

export function showAuthMessage(message) {
  setFormError(message);
}

export function refreshAuthStrings() {
  setMode(mode);
}

export function initAuth({ onAuthenticated }) {
  onSuccess = onAuthenticated;
  const tabs = $$(".tabs .tab");
  tabs.forEach((tab) => {
    tab.addEventListener("click", () => setMode(tab.dataset.mode));
    tab.addEventListener("keydown", (event) => {
      if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
        event.preventDefault();
        setMode(mode === "login" ? "register" : "login", { focus: true });
      }
    });
  });

  $("#auth-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    const email = $("#auth-email").value.trim();
    const password = $("#auth-password").value;
    setFormError("");
    if (!validate(email, password)) {
      $("#auth-form [aria-invalid='true']")?.focus();
      return;
    }
    const button = $("#auth-submit");
    button.disabled = true;
    button.textContent = t("auth.working");
    try {
      const user = mode === "login" ? await api.login(email, password) : await api.register(email, password);
      $("#auth-password").value = "";
      onSuccess(user);
    } catch (error) {
      const localized = mode === "login" && error.status === 401 ? t("auth.invalidCredentials") : error.message;
      setFormError(localized || t("auth.failed"));
    } finally {
      button.disabled = false;
      button.textContent = t(mode === "login" ? "auth.submitLogin" : "auth.submitRegister");
    }
  });

  setMode("login");
}
