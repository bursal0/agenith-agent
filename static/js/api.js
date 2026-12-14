// Thin client for the Agenith HTTP API (see docs/V1_PLAN.md).
import { t } from "./i18n.js";

export class ApiError extends Error {
  constructor(message, status) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}

let unauthorizedHandler = () => {};

/** Called whenever a protected request answers 401. */
export function onUnauthorized(fn) {
  unauthorizedHandler = fn;
}

/** FastAPI returns `detail` as a string, or as a list of validation errors (422). */
export function detailMessage(payload, status) {
  const detail = payload && payload.detail;
  if (typeof detail === "string" && detail.trim()) return detail;
  if (Array.isArray(detail) && detail.length) {
    return detail
      .map((item) => {
        if (typeof item === "string") return item;
        const field = Array.isArray(item.loc) ? item.loc.filter((p) => p !== "body").join(".") : "";
        const msg = (item.msg || "").replace(/^Value error, /, "");
        return field ? `${field}: ${msg}` : msg;
      })
      .join(" ");
  }
  return t("error.generic", { status });
}

async function parseBody(response) {
  if (response.status === 204) return null;
  const text = await response.text();
  if (!text) return null;
  try {
    return JSON.parse(text);
  } catch {
    return { detail: text.slice(0, 300) };
  }
}

async function request(method, path, { json, form, signal, quiet401 = false } = {}) {
  const init = { method, credentials: "same-origin", headers: { Accept: "application/json" }, signal };
  if (json !== undefined) {
    init.headers["Content-Type"] = "application/json";
    init.body = JSON.stringify(json);
  } else if (form) {
    init.body = form;
  }

  let response;
  try {
    response = await fetch(path, init);
  } catch (error) {
    if (error.name === "AbortError") throw error;
    throw new ApiError(t("error.network"), 0);
  }

  const payload = await parseBody(response);
  if (!response.ok) {
    if (response.status === 401 && !quiet401) unauthorizedHandler();
    throw new ApiError(detailMessage(payload, response.status), response.status);
  }
  return payload;
}

export const api = {
  me: () => request("GET", "/auth/me", { quiet401: true }),
  login: (email, password) => request("POST", "/auth/login", { json: { email, password }, quiet401: true }),
  register: (email, password) => request("POST", "/auth/register", { json: { email, password }, quiet401: true }),
  logout: () => request("POST", "/auth/logout", { quiet401: true }),

  listDocuments: () => request("GET", "/documents"),
  deleteDocument: (id) => request("DELETE", `/documents/${encodeURIComponent(id)}`),

  listConversations: () => request("GET", "/conversations"),
  getConversation: (sessionId) => request("GET", `/conversations/${encodeURIComponent(sessionId)}`),
  deleteConversation: (sessionId) => request("DELETE", `/conversations/${encodeURIComponent(sessionId)}`),

  /** POST /ask as multipart. `documentIds` is sent as a repeated form field. */
  ask({ message, sessionId, documentIds = [], file = null, signal }) {
    const form = new FormData();
    form.append("message", message);
    if (sessionId) form.append("session_id", sessionId);
    documentIds.forEach((id) => form.append("document_ids", String(id)));
    if (file) form.append("file", file, file.name);
    return request("POST", "/ask", { form, signal });
  },

  /** POST /documents through XHR so we get upload progress events. */
  uploadDocument(file, onProgress = () => {}) {
    return new Promise((resolve, reject) => {
      const xhr = new XMLHttpRequest();
      xhr.open("POST", "/documents");
      xhr.withCredentials = true;
      xhr.setRequestHeader("Accept", "application/json");
      xhr.upload.addEventListener("progress", (event) => {
        if (event.lengthComputable) onProgress(event.loaded / event.total);
      });
      xhr.upload.addEventListener("load", () => onProgress(1));
      xhr.addEventListener("load", () => {
        let payload = null;
        try { payload = xhr.responseText ? JSON.parse(xhr.responseText) : null; } catch { payload = { detail: xhr.responseText.slice(0, 300) }; }
        if (xhr.status >= 200 && xhr.status < 300) {
          resolve(payload);
          return;
        }
        if (xhr.status === 401) unauthorizedHandler();
        reject(new ApiError(detailMessage(payload, xhr.status), xhr.status));
      });
      xhr.addEventListener("error", () => reject(new ApiError(t("error.network"), 0)));
      xhr.addEventListener("abort", () => reject(new ApiError(t("error.network"), 0)));
      const form = new FormData();
      form.append("file", file, file.name);
      xhr.send(form);
    });
  },
};

/** crypto.randomUUID only exists in secure contexts; fall back for plain-http deployments. */
export function newSessionId() {
  if (window.crypto && typeof crypto.randomUUID === "function") return crypto.randomUUID();
  const bytes = crypto.getRandomValues(new Uint8Array(16));
  bytes[6] = (bytes[6] & 0x0f) | 0x40;
  bytes[8] = (bytes[8] & 0x3f) | 0x80;
  const hex = [...bytes].map((b) => b.toString(16).padStart(2, "0")).join("");
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-${hex.slice(12, 16)}-${hex.slice(16, 20)}-${hex.slice(20)}`;
}
