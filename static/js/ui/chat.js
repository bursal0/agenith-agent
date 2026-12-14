// Chat thread, composer and the /ask round trip.
import { api, newSessionId } from "../api.js";
import { t, formatBytes } from "../i18n.js";
import { state, on } from "../state.js";
import { $, $$, h, toast, prefersReducedMotion } from "./dom.js";
import { renderUser, renderAssistant, renderPending } from "./message.js";
import { loadConversations, renderConversations, conversationTitle } from "./conversations.js";
import { addDocuments, validatePdf } from "./library.js";

const input = () => $("#composer-input");
let loadToken = 0;

// ------------------------------------------------------------------ thread
function scrollToBottom(smooth = true) {
  const scroller = $("#thread-scroll");
  scroller.scrollTo({ top: scroller.scrollHeight, behavior: smooth && !prefersReducedMotion() ? "smooth" : "auto" });
}

/** Scrolls so the latest question and the start of its answer are in view. */
function revealLastExchange(smooth = true) {
  const users = $$("#thread .msg-user");
  const question = users[users.length - 1];
  if (!question) return scrollToBottom(smooth);
  requestAnimationFrame(() => {
    const scroller = $("#thread-scroll");
    const top = question.offsetTop - scroller.offsetTop - 24;
    scroller.scrollTo({ top: Math.max(0, top), behavior: smooth && !prefersReducedMotion() ? "smooth" : "auto" });
  });
}

function renderThread() {
  const thread = $("#thread");
  const nodes = state.messages.map((message, index) => {
    if (message.role === "user") {
      return renderUser(message, { onRetry: message.error ? () => retry(index) : null });
    }
    return renderAssistant(message);
  });
  if (state.sending) nodes.push(renderPending());
  thread.replaceChildren(...nodes);
  $("#empty-state").hidden = state.messages.length > 0 || state.sending;
  document.body.classList.toggle("has-thread", state.messages.length > 0 || state.sending);
}

function setTitle() {
  const title = (state.sessionId && conversationTitle(state.sessionId)) || firstUserLine() || t("chat.untitled");
  $("#chat-title").textContent = title;
  document.title = state.messages.length ? `${title} — Agenith` : "Agenith";
}

function firstUserLine() {
  const first = state.messages.find((m) => m.role === "user");
  return first ? first.content.slice(0, 60) : null;
}

function announce(text) {
  const region = $("#announcer");
  region.textContent = "";
  setTimeout(() => { region.textContent = text; }, 50);
}

// ----------------------------------------------------------- conversations
function setHash(sessionId) {
  const target = sessionId ? `#/c/${encodeURIComponent(sessionId)}` : "";
  if (location.hash !== target) history.replaceState(null, "", sessionId ? target : location.pathname + location.search);
}

export function sessionFromHash() {
  const match = /^#\/c\/(.+)$/.exec(location.hash);
  return match ? decodeURIComponent(match[1]) : null;
}

export function newChat({ focus = true } = {}) {
  loadToken += 1;
  state.sessionId = null;
  state.messages = [];
  state.sending = false;
  setHash(null);
  renderThread();
  renderConversations();
  setTitle();
  updateComposer();
  if (focus) input().focus();
}

export async function openConversation(sessionId) {
  if (!sessionId) return newChat();
  const token = ++loadToken;
  state.sessionId = sessionId;
  state.sending = false;
  setHash(sessionId);
  renderConversations();
  $("#thread").replaceChildren();
  $("#empty-state").hidden = true;
  $("#thread-scroll").classList.add("is-loading");
  try {
    const data = await api.getConversation(sessionId);
    if (token !== loadToken) return;
    state.messages = (data.messages || []).map((m) => ({
      role: m.role === "user" ? "user" : "assistant",
      content: m.content || "",
      sources: m.sources || [],
      steps: m.steps || [],
      created_at: m.created_at,
    }));
    if (data.title && !conversationTitle(sessionId)) {
      state.conversations.unshift({ session_id: sessionId, title: data.title, created_at: data.created_at, updated_at: data.updated_at });
      renderConversations();
    }
  } catch (error) {
    if (token !== loadToken) return;
    if (error.status === 401) return;
    toast(error.status === 404 ? t("chat.notFound") : `${t("chat.loadFailed")} ${error.message}`, { tone: "error" });
    if (error.status === 404) {
      newChat({ focus: false });
      return;
    }
    state.messages = [];
  } finally {
    if (token === loadToken) $("#thread-scroll").classList.remove("is-loading");
  }
  renderThread();
  setTitle();
  updateComposer();
  revealLastExchange(false);
}

export function onConversationDeleted(sessionId) {
  if (sessionId === state.sessionId) newChat({ focus: false });
}

// ---------------------------------------------------------------- composer
function autoGrow() {
  const el = input();
  el.style.height = "auto";
  el.style.height = `${Math.min(el.scrollHeight, 240)}px`;
}

function updateComposer() {
  const hasText = input().value.trim().length > 0;
  $("#send-btn").disabled = state.sending || !hasText;
  input().readOnly = state.sending;
  $("#attach-btn").disabled = state.sending;
  $("#composer").classList.toggle("is-sending", state.sending);
  $("#composer").setAttribute("aria-busy", String(state.sending));
}

export function updateScope() {
  const pill = $("#scope-pill");
  const count = state.selectedDocIds.size;
  let label = t("scope.all");
  if (state.attachment) label = t("scope.attachment");
  else if (count) label = t("scope.some", { n: count });
  $("#scope-text").textContent = label;
  pill.classList.toggle("is-scoped", Boolean(count || state.attachment));
  pill.setAttribute("aria-label", `${t("scope.label")}: ${label}`);
  $("#scope-clear").hidden = !count || Boolean(state.attachment);
  input().placeholder = count ? t("chat.placeholderScoped") : t("chat.placeholder");
}

function setAttachment(file) {
  state.attachment = file;
  const box = $("#attachment");
  box.hidden = !file;
  if (file) {
    $("#attachment-name").textContent = file.name;
    $("#attachment-size").textContent = formatBytes(file.size);
  }
  updateScope();
}

async function send(text, { file = state.attachment, documentIds = [...state.selectedDocIds] } = {}) {
  const message = text.trim();
  if (!message || state.sending) return;

  if (!state.sessionId) state.sessionId = newSessionId();
  const sessionId = state.sessionId;
  const token = loadToken;

  const userMessage = { role: "user", content: message, attachmentName: file?.name, attachmentSize: file?.size, file, documentIds };
  state.messages.push(userMessage);
  state.sending = true;
  input().value = "";
  autoGrow();
  setAttachment(null);
  renderThread();
  setTitle();
  updateComposer();
  scrollToBottom();

  try {
    const data = await api.ask({ message, sessionId, documentIds: file ? [] : documentIds, file });
    if (token !== loadToken) {
      loadConversations();
      return;
    }
    if (data.session_id && data.session_id !== state.sessionId) state.sessionId = data.session_id;
    delete userMessage.file;
    state.messages.push({ role: "assistant", content: data.response || "", sources: data.sources || [], steps: data.steps || [] });
    if (Array.isArray(data.documents) && data.documents.length) {
      addDocuments(data.documents);
      data.documents.forEach((d) => toast(t("chat.ingested", { name: d.filename })));
    }
    setHash(state.sessionId);
    announce(t("chat.newAnswer"));
    loadConversations().then(setTitle);
  } catch (error) {
    if (token !== loadToken) return;
    if (error.status === 401) return;
    userMessage.error = error.message;
    toast(error.message, { tone: "error" });
  } finally {
    if (token === loadToken) {
      state.sending = false;
      renderThread();
      updateComposer();
      // Bring the question + start of the new answer into view rather than the end of it.
      if (userMessage.error) scrollToBottom();
      else revealLastExchange();
    }
  }
}

function retry(index) {
  const failed = state.messages[index];
  if (!failed || state.sending) return;
  state.messages.splice(index, 1);
  send(failed.content, { file: failed.file || null, documentIds: failed.documentIds || [] });
}

export function initChat() {
  const el = input();
  el.addEventListener("input", () => {
    autoGrow();
    updateComposer();
  });
  el.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey && !event.isComposing && event.keyCode !== 229) {
      event.preventDefault();
      send(el.value);
    }
  });
  $("#composer").addEventListener("submit", (event) => {
    event.preventDefault();
    send(el.value);
  });

  const fileInput = $("#composer-file");
  $("#attach-btn").addEventListener("click", () => fileInput.click());
  fileInput.addEventListener("change", () => {
    const [file] = fileInput.files;
    fileInput.value = "";
    if (!file) return;
    const problem = validatePdf(file);
    if (problem) {
      toast(problem, { tone: "error" });
      return;
    }
    setAttachment(file);
    el.focus();
  });
  $("#attachment-remove").addEventListener("click", () => {
    setAttachment(null);
    el.focus();
  });

  $$(".example").forEach((button) => {
    button.addEventListener("click", () => send(button.textContent));
  });

  on("scope", updateScope);
  updateScope();
  updateComposer();
}

export function rerenderChat() {
  renderThread();
  setTitle();
  updateScope();
}
