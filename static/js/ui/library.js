// Document library panel: upload (drag & drop + picker), list, delete, scope selection.
import { api } from "../api.js";
import { t, formatBytes, formatDate, relativeTime } from "../i18n.js";
import { state, emit, saveScope } from "../state.js";
import { $, h, icon, toast, confirmDialog } from "./dom.js";

const MAX_BYTES = 20 * 1024 * 1024;

export function isPdf(file) {
  return file && (file.type === "application/pdf" || /\.pdf$/i.test(file.name));
}

/** Returns an error message for a file that cannot be uploaded, or null. */
export function validatePdf(file) {
  if (!isPdf(file)) return t("chat.pdfOnly");
  if (file.size > MAX_BYTES) return t("chat.tooLarge");
  return null;
}

export async function loadDocuments() {
  try {
    const docs = await api.listDocuments();
    state.documents = Array.isArray(docs) ? docs : [];
  } catch (error) {
    if (error.status === 401) return;
    if (error.status !== 404) toast(`${t("docs.loadFailed")} ${error.message}`, { tone: "error" });
    state.documents = [];
  }
  pruneScope();
  renderLibrary();
}

function pruneScope() {
  const ids = new Set(state.documents.map((d) => d.id));
  let changed = false;
  state.selectedDocIds.forEach((id) => {
    if (!ids.has(id)) {
      state.selectedDocIds.delete(id);
      changed = true;
    }
  });
  if (changed) saveScope();
}

export function addDocuments(docs) {
  const known = new Set(state.documents.map((d) => d.id));
  const fresh = docs.filter((d) => d && !known.has(d.id));
  state.documents = [...fresh, ...state.documents];
  renderLibrary();
}

export function renderLibrary() {
  const list = $("#document-list");
  list.replaceChildren(
    ...state.documents.map((doc) => {
      const checked = state.selectedDocIds.has(doc.id);
      const checkboxId = `doc-check-${doc.id}`;
      return h(
        "li.doc",
        { class: checked ? "is-selected" : "" },
        h("input.doc-check", {
          type: "checkbox",
          id: checkboxId,
          checked,
          "aria-label": t("docs.select", { name: doc.filename }),
          onchange: (event) => {
            if (event.target.checked) state.selectedDocIds.add(doc.id);
            else state.selectedDocIds.delete(doc.id);
            saveScope();
            renderLibrary();
            $(`#doc-check-${doc.id}`)?.focus();
          },
        }),
        h(
          "label.doc-body",
          { for: checkboxId },
          h("span.doc-name", { title: doc.filename }, doc.filename),
          h(
            "span.doc-meta",
            {},
            h("span", {}, t("docs.pages", { n: doc.page_count ?? "?" })),
            h("span", {}, t("docs.chunks", { n: doc.chunk_count ?? "?" })),
            h("span", {}, formatBytes(doc.size_bytes)),
            h("time", { datetime: doc.created_at, title: formatDate(doc.created_at) }, relativeTime(doc.created_at)),
          ),
        ),
        h(
          "button.icon-btn.icon-btn-sm.doc-delete",
          { type: "button", "aria-label": `${t("docs.delete")}: ${doc.filename}`, title: t("docs.delete"), onclick: () => removeDocument(doc) },
          icon("trash", { size: 15 }),
        ),
      );
    }),
  );
  $("#library-empty").hidden = state.documents.length > 0 || $("#uploads").children.length > 0;
  const total = state.documents.length;
  $("#library-total").textContent = total ? String(total) : "";
  const badge = $("#library-count");
  badge.hidden = !total;
  badge.textContent = state.selectedDocIds.size ? `${state.selectedDocIds.size}/${total}` : String(total);

  const scoped = state.selectedDocIds.size > 0;
  $("#library-scope-text").textContent = scoped ? t("docs.selectedHint") : t("docs.allHint");
  $("#library-scope").classList.toggle("is-scoped", scoped);
  $("#library-clear").hidden = !scoped;
  $("#library-scope").hidden = total === 0;
  emit("scope");
}

async function removeDocument(doc) {
  const ok = await confirmDialog({ title: t("confirm.deleteDocTitle"), message: t("confirm.deleteDoc", { name: doc.filename }) });
  if (!ok) return;
  try {
    await api.deleteDocument(doc.id);
    state.documents = state.documents.filter((d) => d.id !== doc.id);
    if (state.selectedDocIds.delete(doc.id)) saveScope();
    renderLibrary();
    toast(t("docs.deleted", { name: doc.filename }));
  } catch (error) {
    if (error.status !== 401) toast(error.message, { tone: "error" });
  }
}

async function uploadOne(file) {
  const problem = validatePdf(file);
  if (problem) {
    toast(`${file.name}: ${problem}`, { tone: "error" });
    return;
  }
  const bar = h("span.upload-bar-fill");
  const status = h("span.upload-status", {}, t("docs.uploading", { pct: 0 }));
  const row = h(
    "li.upload",
    {},
    icon("doc", { size: 16 }),
    h("span.upload-main", {}, h("span.upload-name", {}, file.name), h("span.upload-bar", { role: "progressbar", "aria-valuemin": "0", "aria-valuemax": "100", "aria-valuenow": "0", "aria-label": file.name }, bar)),
    status,
  );
  $("#uploads").append(row);
  $("#library-empty").hidden = true;
  const progressEl = row.querySelector(".upload-bar");

  try {
    const doc = await api.uploadDocument(file, (fraction) => {
      const pct = Math.round(fraction * 100);
      bar.style.width = `${pct}%`;
      progressEl.setAttribute("aria-valuenow", String(pct));
      status.textContent = pct >= 100 ? t("docs.processing") : t("docs.uploading", { pct });
      row.classList.toggle("is-processing", pct >= 100);
    });
    row.remove();
    if (doc) addDocuments([doc]);
    toast(t("docs.uploaded", { name: file.name }));
  } catch (error) {
    row.remove();
    renderLibrary();
    if (error.status !== 401) toast(`${file.name}: ${error.message}`, { tone: "error" });
  }
}

export function uploadFiles(files) {
  return Promise.all([...files].map(uploadOne));
}

export function initLibrary() {
  const zone = $("#dropzone");
  const input = $("#library-file");

  input.addEventListener("change", () => {
    if (input.files.length) uploadFiles(input.files);
    input.value = "";
  });

  zone.addEventListener("keydown", (event) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      input.click();
    }
  });

  let depth = 0;
  zone.addEventListener("dragenter", (event) => {
    event.preventDefault();
    depth += 1;
    zone.classList.add("is-over");
  });
  zone.addEventListener("dragover", (event) => {
    event.preventDefault();
    event.dataTransfer.dropEffect = "copy";
  });
  zone.addEventListener("dragleave", () => {
    depth = Math.max(0, depth - 1);
    if (!depth) zone.classList.remove("is-over");
  });
  zone.addEventListener("drop", (event) => {
    event.preventDefault();
    depth = 0;
    zone.classList.remove("is-over");
    if (event.dataTransfer.files.length) uploadFiles(event.dataTransfer.files);
  });

  $("#library-clear").addEventListener("click", () => {
    state.selectedDocIds.clear();
    saveScope();
    renderLibrary();
  });
}
