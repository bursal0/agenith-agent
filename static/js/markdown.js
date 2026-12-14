// Small, safe Markdown renderer. Every piece of input text is HTML-escaped before any
// markup is produced, and only http(s)/mailto links are emitted.

export function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

const SAFE_URL = /^(https?:\/\/|mailto:)[^\s"'<>]+$/i;

/**
 * Inline formatting on raw text. `cite(n)` returns the HTML for citation n or null
 * to leave the literal "[n]" in place.
 */
function renderInline(raw, cite) {
  const slots = [];
  const stash = (html) => `\u0000${slots.push(html) - 1}\u0000`;

  // 1. Code spans: content is escaped and shielded from further formatting.
  let text = raw.replace(/(`+)([^`]|[^`][\s\S]*?[^`])\1(?!`)/g, (_, __, code) => stash(`<code>${escapeHtml(code.trim())}</code>`));

  // 2. Links [label](url). Unsafe urls fall back to plain text.
  text = text.replace(/\[([^\]\n]+)\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g, (match, label, url) => {
    if (!SAFE_URL.test(url)) return match;
    return stash(`<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${renderInline(label, () => null)}</a>`);
  });

  // 3. Citations: [1], [2, 3], [1-2] and runs like [1][2].
  text = text.replace(/\[(\d{1,3}(?:\s*[,–-]\s*\d{1,3})*)\]/g, (match, body) => {
    const numbers = [];
    body.split(",").forEach((part) => {
      const range = part.split(/[–-]/).map((n) => parseInt(n, 10));
      if (range.length === 2 && range[1] >= range[0] && range[1] - range[0] < 20) {
        for (let n = range[0]; n <= range[1]; n += 1) numbers.push(n);
      } else {
        numbers.push(range[0]);
      }
    });
    const chips = numbers.map((n) => cite(n));
    if (chips.some((c) => c === null)) return match;
    return stash(chips.join(""));
  });

  // 4. Escape what is left, then apply emphasis on the escaped text.
  text = escapeHtml(text)
    .replace(/\*\*(?=\S)([\s\S]*?\S)\*\*/g, "<strong>$1</strong>")
    .replace(/__(?=\S)([\s\S]*?\S)__/g, "<strong>$1</strong>")
    .replace(/(^|[^*\w])\*(?=\S)([^*\n]*?\S)\*(?!\*)/g, "$1<em>$2</em>")
    .replace(/(^|[^_\w])_(?=\S)([^_\n]*?\S)_(?![_\w])/g, "$1<em>$2</em>");

  // eslint-disable-next-line no-control-regex
  return text.replace(/\u0000(\d+)\u0000/g, (_, i) => slots[Number(i)]);
}

const LIST_ITEM = /^(\s*)([-*+]|\d{1,3}[.)])\s+(.*)$/;

function renderList(lines, start, cite) {
  // Builds nested lists based on indentation; returns [html, nextIndex].
  const stack = [];
  let html = "";
  let i = start;
  let lastItemOpen = false;

  const open = (indent, ordered, startNum) => {
    stack.push({ indent, ordered });
    const startAttr = ordered && startNum !== 1 ? ` start="${startNum}"` : "";
    html += ordered ? `<ol${startAttr}>` : "<ul>";
    lastItemOpen = false;
  };
  const close = () => {
    const top = stack.pop();
    if (lastItemOpen) html += "</li>";
    html += top.ordered ? "</ol>" : "</ul>";
    lastItemOpen = stack.length > 0;
  };

  while (i < lines.length) {
    const line = lines[i];
    const match = LIST_ITEM.exec(line);
    if (!match) {
      // Continuation line of the previous item (indented, non-empty).
      if (line.trim() && /^\s{2,}/.test(line) && stack.length) {
        html += ` ${renderInline(line.trim(), cite)}`;
        i += 1;
        continue;
      }
      break;
    }
    const indent = match[1].replace(/\t/g, "    ").length;
    const ordered = /\d/.test(match[2]);
    const num = parseInt(match[2], 10) || 1;

    if (!stack.length || indent > stack[stack.length - 1].indent + 1) {
      if (stack.length && !lastItemOpen) html += "<li>";
      open(indent, ordered, num);
    } else {
      while (stack.length > 1 && indent < stack[stack.length - 1].indent) close();
      if (stack[stack.length - 1].ordered !== ordered && indent === stack[stack.length - 1].indent) {
        close();
        open(indent, ordered, num);
      }
    }
    if (lastItemOpen) html += "</li>";
    html += `<li>${renderInline(match[3], cite)}`;
    lastItemOpen = true;
    i += 1;
  }
  while (stack.length) close();
  return [html, i];
}

/**
 * Renders Markdown to an HTML string.
 * @param {string} source
 * @param {{cite?: (n:number) => string|null}} options
 */
export function renderMarkdown(source, { cite = () => null } = {}) {
  const lines = String(source ?? "").replace(/\r\n?/g, "\n").split("\n");
  let html = "";
  let paragraph = [];

  const flushParagraph = () => {
    if (!paragraph.length) return;
    html += `<p>${paragraph.map((l) => renderInline(l.trim(), cite)).join("<br>")}</p>`;
    paragraph = [];
  };

  let i = 0;
  while (i < lines.length) {
    const line = lines[i];

    const fence = /^\s*(```|~~~)\s*([\w+-]*)\s*$/.exec(line);
    if (fence) {
      flushParagraph();
      const body = [];
      i += 1;
      while (i < lines.length && !lines[i].trim().startsWith(fence[1])) {
        body.push(lines[i]);
        i += 1;
      }
      i += 1; // closing fence (or end of input)
      const lang = fence[2] ? ` data-lang="${escapeHtml(fence[2])}"` : "";
      html += `<pre${lang}><code>${escapeHtml(body.join("\n"))}</code></pre>`;
      continue;
    }

    if (!line.trim()) {
      flushParagraph();
      i += 1;
      continue;
    }

    const heading = /^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$/.exec(line);
    if (heading) {
      flushParagraph();
      // Answers live inside a page that already has h1/h2; shift levels down.
      const level = Math.min(heading[1].length + 2, 6);
      html += `<h${level}>${renderInline(heading[2], cite)}</h${level}>`;
      i += 1;
      continue;
    }

    if (/^\s{0,3}([-*_])(\s*\1){2,}\s*$/.test(line)) {
      flushParagraph();
      html += "<hr>";
      i += 1;
      continue;
    }

    if (/^\s{0,3}>/.test(line)) {
      flushParagraph();
      const quote = [];
      while (i < lines.length && /^\s{0,3}>/.test(lines[i])) {
        quote.push(lines[i].replace(/^\s{0,3}>\s?/, ""));
        i += 1;
      }
      html += `<blockquote>${renderMarkdown(quote.join("\n"), { cite })}</blockquote>`;
      continue;
    }

    if (LIST_ITEM.test(line) && (!paragraph.length || !/^\s/.test(line))) {
      flushParagraph();
      const [listHtml, next] = renderList(lines, i, cite);
      html += listHtml;
      i = next;
      continue;
    }

    paragraph.push(line);
    i += 1;
  }
  flushParagraph();
  return html;
}
