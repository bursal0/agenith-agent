// Sidebar conversation history.
import { api } from "../api.js";
import { t, relativeTime, formatDate } from "../i18n.js";
import { state } from "../state.js";
import { $, h, icon, toast, confirmDialog } from "./dom.js";

let handlers = { open: () => {}, deleted: () => {} };

export function initConversations(options) {
  handlers = { ...handlers, ...options };
}

export async function loadConversations() {
  try {
    const items = await api.listConversations();
    state.conversations = Array.isArray(items) ? items : [];
  } catch (error) {
    if (error.status === 401) return;
    toast(`${t("nav.loadFailed")} ${error.message}`, { tone: "error" });
  }
  renderConversations();
}

export function conversationTitle(sessionId) {
  const item = state.conversations.find((c) => c.session_id === sessionId);
  return item?.title || null;
}

export function renderConversations() {
  const list = $("#conversation-list");
  list.replaceChildren(
    ...state.conversations.map((conv) => {
      const active = conv.session_id === state.sessionId;
      const title = conv.title || t("chat.untitled");
      const stamp = conv.updated_at || conv.created_at;
      return h(
        "li.conv",
        { class: active ? "is-active" : "" },
        h(
          "a.conv-link",
          {
            href: `#/c/${encodeURIComponent(conv.session_id)}`,
            "aria-current": active ? "page" : false,
            onclick: (event) => {
              event.preventDefault();
              handlers.open(conv.session_id);
            },
          },
          h("span.conv-title", {}, title),
          h("time.conv-time", { datetime: stamp, title: formatDate(stamp) }, relativeTime(stamp)),
        ),
        h(
          "button.icon-btn.icon-btn-sm.conv-delete",
          { type: "button", "aria-label": `${t("nav.delete")}: ${title}`, title: t("nav.delete"), onclick: () => removeConversation(conv) },
          icon("trash", { size: 15 }),
        ),
      );
    }),
  );
  $("#history-empty").hidden = state.conversations.length > 0;
}

async function removeConversation(conv) {
  const title = conv.title || t("chat.untitled");
  const ok = await confirmDialog({ title: t("confirm.deleteChatTitle"), message: t("confirm.deleteChat", { title }) });
  if (!ok) return;
  try {
    await api.deleteConversation(conv.session_id);
    state.conversations = state.conversations.filter((c) => c.session_id !== conv.session_id);
    renderConversations();
    handlers.deleted(conv.session_id);
  } catch (error) {
    if (error.status !== 401) toast(error.message, { tone: "error" });
  }
}
