// Agenith web app entry point.
import { api, onUnauthorized } from "./api.js";
import { t, getLang, setLang, onLangChange, applyStaticStrings, LANGUAGES } from "./i18n.js";
import { state, loadScope, saveScope } from "./state.js";
import { $, $$, hydrateIcons, icon } from "./ui/dom.js";
import { initAuth, showAuthMessage, refreshAuthStrings } from "./ui/auth.js";
import { initChat, newChat, openConversation, onConversationDeleted, sessionFromHash, rerenderChat } from "./ui/chat.js";
import { initConversations, loadConversations, renderConversations } from "./ui/conversations.js";
import { initLibrary, loadDocuments, renderLibrary } from "./ui/library.js";

const THEME_KEY = "agenith_theme";
const LIBRARY_KEY = "agenith_library_open";
const drawerLibrary = window.matchMedia("(max-width: 1199px)");
const drawerSidebar = window.matchMedia("(max-width: 859px)");

// ------------------------------------------------------------------ theme
function currentTheme() {
  const explicit = document.documentElement.dataset.theme;
  if (explicit) return explicit;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function renderThemeButtons() {
  const theme = currentTheme();
  $$(".js-theme-toggle").forEach((button) => {
    const next = theme === "dark" ? "light" : "dark";
    button.replaceChildren(icon(theme === "dark" ? "sun" : "moon"));
    const label = t(next === "dark" ? "nav.themeDark" : "nav.themeLight");
    button.setAttribute("aria-label", label);
    button.title = label;
  });
}

function toggleTheme() {
  const next = currentTheme() === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  localStorage.setItem(THEME_KEY, next);
  renderThemeButtons();
}

// --------------------------------------------------------------- language
function renderLangButtons() {
  const current = getLang();
  const next = LANGUAGES[(LANGUAGES.indexOf(current) + 1) % LANGUAGES.length];
  $$(".js-lang-toggle").forEach((button) => {
    button.textContent = next.toUpperCase();
    button.setAttribute("aria-label", `${t("nav.language")}: ${next.toUpperCase()}`);
    button.title = t("nav.language");
    button.lang = next;
  });
}

// ----------------------------------------------------------------- drawers
function setLibraryOpen(open, { persist = true, focus = false } = {}) {
  document.body.classList.toggle("library-open", open);
  $("#toggle-library").setAttribute("aria-expanded", String(open));
  if (persist && !drawerLibrary.matches) localStorage.setItem(LIBRARY_KEY, open ? "1" : "0");
  syncScrim();
  if (open && focus && drawerLibrary.matches) $("#close-library").focus();
}

function setSidebarOpen(open) {
  document.body.classList.toggle("sidebar-open", open);
  $("#open-sidebar").setAttribute("aria-expanded", String(open));
  syncScrim();
  if (open) $("#new-chat").focus();
}

function syncScrim() {
  const libraryDrawer = drawerLibrary.matches && document.body.classList.contains("library-open");
  const sidebarDrawer = drawerSidebar.matches && document.body.classList.contains("sidebar-open");
  $("#scrim").hidden = !(libraryDrawer || sidebarDrawer);
  // Keep background content out of the tab order while a drawer is open.
  $("#main").inert = libraryDrawer || sidebarDrawer;
  $("#sidebar").inert = (drawerSidebar.matches && !sidebarDrawer) || (libraryDrawer && !sidebarDrawer);
  $("#library").inert = drawerLibrary.matches && !libraryDrawer;
}

function applyLayout() {
  if (drawerLibrary.matches) {
    setLibraryOpen(false, { persist: false });
  } else {
    setLibraryOpen(localStorage.getItem(LIBRARY_KEY) !== "0", { persist: false });
  }
  if (!drawerSidebar.matches) document.body.classList.remove("sidebar-open");
  syncScrim();
}

function closeDrawers() {
  if (drawerSidebar.matches) setSidebarOpen(false);
  if (drawerLibrary.matches) setLibraryOpen(false);
}

// ---------------------------------------------------------------- screens
function showScreen(name) {
  $("#boot").hidden = true;
  $("#auth-view").hidden = name !== "auth";
  $("#app-view").hidden = name !== "app";
  document.body.dataset.screen = name;
}

function setUser(user) {
  state.user = user;
  const email = user?.email || "";
  $("#account-email").textContent = email;
  $("#account-email").title = email;
  $("#account-avatar").textContent = email ? email[0].toUpperCase() : "";
}

async function enterApp(user) {
  setUser(user);
  showScreen("app");
  applyLayout();
  const fromHash = sessionFromHash();
  await Promise.all([loadConversations(), loadDocuments()]);
  if (fromHash) await openConversation(fromHash);
  else newChat({ focus: !drawerSidebar.matches });
}

function enterAuth(message = "") {
  state.user = null;
  state.messages = [];
  state.sessionId = null;
  state.conversations = [];
  state.documents = [];
  showScreen("auth");
  showAuthMessage(message);
  $("#auth-email").focus();
}

let unauthorizedShown = false;
onUnauthorized(() => {
  if (document.body.dataset.screen !== "app" || unauthorizedShown) return;
  unauthorizedShown = true;
  enterAuth(t("auth.sessionExpired"));
  setTimeout(() => { unauthorizedShown = false; }, 500);
});

// -------------------------------------------------------------------- boot
async function boot() {
  hydrateIcons();
  applyStaticStrings();
  renderThemeButtons();
  renderLangButtons();
  loadScope();

  $$(".js-theme-toggle").forEach((b) => b.addEventListener("click", toggleTheme));
  $$(".js-lang-toggle").forEach((b) =>
    b.addEventListener("click", () => setLang(LANGUAGES[(LANGUAGES.indexOf(getLang()) + 1) % LANGUAGES.length])),
  );
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", renderThemeButtons);

  onLangChange(() => {
    renderThemeButtons();
    renderLangButtons();
    refreshAuthStrings();
    if (document.body.dataset.screen === "app") {
      renderConversations();
      renderLibrary();
      rerenderChat();
    }
  });

  initAuth({ onAuthenticated: enterApp });
  initConversations({
    open: (id) => {
      if (drawerSidebar.matches) setSidebarOpen(false);
      openConversation(id);
    },
    deleted: onConversationDeleted,
  });
  initLibrary();
  initChat();

  $("#new-chat").addEventListener("click", () => {
    if (drawerSidebar.matches) setSidebarOpen(false);
    newChat();
  });
  $("#logout").addEventListener("click", async () => {
    try { await api.logout(); } catch { /* the session is gone either way */ }
    enterAuth();
  });
  $("#toggle-library").addEventListener("click", () =>
    setLibraryOpen(!document.body.classList.contains("library-open"), { focus: true }),
  );
  $("#scope-pill").addEventListener("click", () => setLibraryOpen(true, { focus: true }));
  $("#scope-clear").addEventListener("click", () => {
    state.selectedDocIds.clear();
    saveScope();
    renderLibrary();
  });
  $("#close-library").addEventListener("click", () => {
    setLibraryOpen(false);
    $("#toggle-library").focus();
  });
  $("#open-sidebar").addEventListener("click", () => setSidebarOpen(true));
  $(".sidebar-close").addEventListener("click", () => {
    setSidebarOpen(false);
    $("#open-sidebar").focus();
  });
  $("#scrim").addEventListener("click", closeDrawers);
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !$("#confirm-dialog").open) closeDrawers();
  });
  drawerLibrary.addEventListener("change", applyLayout);
  drawerSidebar.addEventListener("change", applyLayout);
  window.addEventListener("hashchange", () => {
    const id = sessionFromHash();
    if (document.body.dataset.screen === "app" && id && id !== state.sessionId) openConversation(id);
  });

  try {
    const user = await api.me();
    await enterApp(user);
  } catch (error) {
    enterAuth(error.status === 401 || error.status === 0 ? (error.status === 0 ? error.message : "") : error.message);
  }
}

boot();
