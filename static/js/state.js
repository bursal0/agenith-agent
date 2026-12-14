// Shared application state with a tiny pub/sub.
const listeners = new Map();

export const state = {
  user: null,
  sessionId: null, // null = new, unsaved chat
  conversations: [],
  documents: [],
  selectedDocIds: new Set(),
  attachment: null, // File waiting to be sent with the next question
  sending: false,
  messages: [],
};

export function on(event, fn) {
  if (!listeners.has(event)) listeners.set(event, new Set());
  listeners.get(event).add(fn);
}

export function emit(event, payload) {
  (listeners.get(event) || []).forEach((fn) => fn(payload));
}

const SCOPE_KEY = "agenith_scope";

export function loadScope() {
  try {
    const ids = JSON.parse(localStorage.getItem(SCOPE_KEY) || "[]");
    state.selectedDocIds = new Set(ids.map(Number).filter(Number.isFinite));
  } catch {
    state.selectedDocIds = new Set();
  }
}

export function saveScope() {
  localStorage.setItem(SCOPE_KEY, JSON.stringify([...state.selectedDocIds]));
  emit("scope");
}
