// Renders a single thread entry: user question, assistant answer, pending state or error.
import { t, formatBytes } from "../i18n.js";
import { renderMarkdown } from "../markdown.js";
import { h, icon, toast, prefersReducedMotion } from "./dom.js";

let counter = 0;

function toolLabel(name) {
  const key = `tool.${name}`;
  const label = t(key);
  if (label !== key) return label;
  const words = String(name || "").replace(/[_-]+/g, " ").trim();
  return words ? words[0].toUpperCase() + words.slice(1) : "—";
}

function compactArgs(args) {
  if (!args || typeof args !== "object" || !Object.keys(args).length) return "";
  return Object.entries(args)
    .map(([key, value]) => {
      let text = typeof value === "string" ? `"${value}"` : JSON.stringify(value);
      if (text && text.length > 120) text = `${text.slice(0, 117)}…`;
      return `${key}: ${text}`;
    })
    .join(", ");
}

function formatScore(score) {
  const n = Number(score);
  if (!Number.isFinite(n)) return null;
  return n.toFixed(2);
}

function flash(el) {
  el.classList.remove("is-flash");
  void el.offsetWidth; // restart the animation
  el.classList.add("is-flash");
  setTimeout(() => el.classList.remove("is-flash"), 1800);
}

function renderSources(sources, uid) {
  const sorted = [...sources].sort((a, b) => (a.index ?? 0) - (b.index ?? 0));
  return h(
    "section.sources",
    { "aria-label": t("chat.sources") },
    h("h3.block-label", {}, t("chat.sources"), h("span.block-count", {}, String(sorted.length))),
    h(
      "ol.source-list",
      {},
      sorted.map((src) => {
        const score = formatScore(src.score);
        const width = Math.max(0, Math.min(1, Number(src.score) || 0));
        return h(
          "li.source",
          { id: `src-${uid}-${src.index}`, tabindex: "-1" },
          h("span.source-num", { "aria-hidden": "true" }, String(src.index)),
          h(
            "div.source-body",
            {},
            h(
              "p.source-head",
              {},
              h("span.sr-only", {}, `${t("chat.citationLabel", { n: src.index })}: `),
              h("span.source-file", { title: src.filename }, src.filename || "—"),
              src.page != null ? h("span.source-page", {}, t("chat.page", { page: src.page })) : null,
            ),
            src.snippet ? h("p.source-snippet", {}, src.snippet) : null,
          ),
          score !== null
            ? h(
                "div.source-score",
                { title: t("chat.score", { score }) },
                h("span.sr-only", {}, t("chat.score", { score })),
                h("span.score-value", { "aria-hidden": "true" }, score),
                h("span.score-bar", { "aria-hidden": "true" }, h("span", { style: `width:${(width * 100).toFixed(0)}%` })),
              )
            : null,
        );
      }),
    ),
  );
}

function renderSteps(steps) {
  return h(
    "details.trace",
    {},
    h(
      "summary",
      {},
      icon("chevron", { size: 14 }),
      h("span.trace-title", {}, t("chat.steps")),
      h("span.block-count", {}, t("chat.stepsCount", { n: steps.length })),
    ),
    h(
      "ol.trace-list",
      {},
      steps.map((step) => {
        const ok = step.success !== false;
        const args = compactArgs(step.arguments);
        return h(
          "li.step",
          { class: ok ? "is-ok" : "is-fail" },
          h("span.step-status", {}, icon(ok ? "check" : "x", { size: 13, label: ok ? t("chat.stepOk") : t("chat.stepFail") })),
          h(
            "div.step-body",
            {},
            h("p.step-tool", {}, h("span.step-name", {}, toolLabel(step.tool)), h("code.step-id", {}, step.tool || "")),
            h("p.step-args", {}, args ? h("code", {}, args) : h("span.muted", {}, t("chat.noArgs"))),
            step.summary ? h("p.step-summary", {}, step.summary) : null,
          ),
        );
      }),
    ),
  );
}

async function copyText(text, button) {
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const area = h("textarea", { style: "position:fixed;opacity:0" });
    area.value = text;
    document.body.append(area);
    area.select();
    const ok = document.execCommand("copy");
    area.remove();
    if (!ok) {
      toast(t("error.copy"), { tone: "error" });
      return;
    }
  }
  const label = button.querySelector(".btn-label");
  button.classList.add("is-done");
  label.textContent = t("chat.copied");
  setTimeout(() => {
    button.classList.remove("is-done");
    label.textContent = t("chat.copy");
  }, 1600);
}

export function renderUser(message, { onRetry } = {}) {
  const node = h(
    "li.msg.msg-user",
    {},
    h("h3.sr-only", {}, t("chat.you")),
    h(
      "div.user-bubble",
      {},
      message.attachmentName
        ? h("p.user-attachment", {}, icon("doc", { size: 14 }), h("span", {}, message.attachmentName), message.attachmentSize ? h("span.muted", {}, formatBytes(message.attachmentSize)) : null)
        : null,
      h("p.user-text", {}, message.content),
    ),
  );
  if (message.error) {
    node.append(
      h(
        "div.msg-error",
        { role: "alert" },
        icon("alert", { size: 16 }),
        h("p", {}, message.error),
        onRetry ? h("button.btn.btn-ghost.btn-sm", { type: "button", onclick: onRetry }, icon("retry", { size: 14 }), t("chat.retry")) : null,
      ),
    );
  }
  return node;
}

export function renderAssistant(message) {
  counter += 1;
  const uid = `a${counter}`;
  const sources = Array.isArray(message.sources) ? message.sources : [];
  const steps = Array.isArray(message.steps) ? message.steps : [];
  const known = new Set(sources.map((s) => Number(s.index)));

  const cite = (n) =>
    known.has(n)
      ? `<button type="button" class="cite" data-cite="${n}" aria-label="${t("chat.citationLabel", { n })}" aria-controls="src-${uid}-${n}">${n}</button>`
      : null;

  const prose = h("div.prose", { html: renderMarkdown(message.content || "", { cite }) });

  prose.addEventListener("click", (event) => {
    const chip = event.target.closest(".cite");
    if (!chip) return;
    const target = document.getElementById(`src-${uid}-${chip.dataset.cite}`);
    if (!target) return;
    target.scrollIntoView({ behavior: prefersReducedMotion() ? "auto" : "smooth", block: "nearest" });
    target.focus({ preventScroll: true });
    flash(target);
  });

  const copyBtn = h(
    "button.btn.btn-ghost.btn-sm.copy-btn",
    { type: "button", onclick: () => copyText(message.content || "", copyBtn) },
    icon("copy", { size: 14 }),
    h("span.btn-label", {}, t("chat.copy")),
  );

  return h(
    "li.msg.msg-assistant",
    {},
    h("span.msg-mark", { "aria-hidden": "true" }, "A"),
    h(
      "article.answer",
      { "aria-label": t("chat.assistant") },
      prose,
      sources.length ? renderSources(sources, uid) : null,
      h("div.answer-foot", {}, steps.length ? renderSteps(steps) : h("span"), copyBtn),
    ),
  );
}

export function renderPending() {
  const started = Date.now();
  const elapsed = h("span.pending-time", {}, "0 sn");
  const node = h(
    "li.msg.msg-assistant.is-pending",
    { "aria-busy": "true" },
    h("span.msg-mark", { "aria-hidden": "true" }, "A"),
    h(
      "div.pending",
      { role: "status" },
      h("span.pending-bars", { "aria-hidden": "true" }, h("i"), h("i"), h("i"), h("i")),
      h("span.pending-label", {}, t("chat.thinking")),
      elapsed,
    ),
  );
  const unit = t("time.secondsShort");
  elapsed.textContent = `0 ${unit}`;
  const timer = setInterval(() => {
    if (!node.isConnected) {
      clearInterval(timer);
      return;
    }
    elapsed.textContent = `${Math.floor((Date.now() - started) / 1000)} ${unit}`;
  }, 1000);
  return node;
}
