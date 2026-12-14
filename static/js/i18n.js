// All user-facing strings live here. Add a language by adding a key to STRINGS.
const STRINGS = {
  tr: {
    "meta.description": "Belgelerine soru soran, kaynak gösteren ve adımlarını açıklayan modüler yapay zekâ agenti.",
    "brand.tagline": "Belge ve agent çalışma alanı",

    "auth.title": "Belgelerine sor, kaynağıyla yanıt al.",
    "auth.lede": "Agenith PDF kütüphanende arar, ilgili sayfaları bulur ve her yanıtta hangi kaynağa dayandığını gösterir.",
    "auth.specimen1": "Rapor, üçüncü çeyrekte işletme giderlerinin %12 azaldığını belirtiyor",
    "auth.specimen2": "; ancak tedarik riskleri hâlâ açık bir soru olarak duruyor",
    "auth.specimenPage1": "s. 14",
    "auth.specimenPage2": "s. 3",
    "auth.point1": "Sayfa düzeyinde atıflar",
    "auth.point2": "Hibrit arama ve yeniden sıralama",
    "auth.point3": "Her adımı görünür agent",
    "auth.login": "Giriş yap",
    "auth.register": "Hesap oluştur",
    "auth.email": "E-posta",
    "auth.password": "Parola",
    "auth.passwordHint": "En az 12 karakter",
    "auth.submitLogin": "Giriş yap",
    "auth.submitRegister": "Hesap oluştur",
    "auth.working": "Bekleyin…",
    "auth.emailInvalid": "Geçerli bir e-posta adresi gir.",
    "auth.passwordShort": "Parola en az 12 karakter olmalı.",
    "auth.passwordRequired": "Parolanı gir.",
    "auth.invalidCredentials": "E-posta veya parola hatalı.",
    "auth.failed": "Giriş yapılamadı.",
    "auth.sessionExpired": "Oturumun sona erdi. Tekrar giriş yap.",

    "nav.newChat": "Yeni sohbet",
    "nav.history": "Sohbetler",
    "nav.emptyHistory": "Henüz sohbet yok. İlk sorunu sorduğunda burada görünecek.",
    "nav.delete": "Sohbeti sil",
    "nav.openMenu": "Menüyü aç",
    "nav.closeMenu": "Menüyü kapat",
    "nav.logout": "Çıkış yap",
    "nav.theme": "Temayı değiştir",
    "nav.themeLight": "Açık tema",
    "nav.themeDark": "Koyu tema",
    "nav.language": "Dil",
    "nav.loadFailed": "Sohbetler yüklenemedi.",

    "chat.untitled": "Yeni sohbet",
    "chat.emptyTitle": "Ne öğrenmek istiyorsun?",
    "chat.emptyLede": "Kütüphanendeki belgelere soru sor ya da bir PDF ekleyip doğrudan onun hakkında konuş. Yanıtlar kaynak numaralarıyla gelir.",
    "chat.example1": "Kütüphanemde hangi belgeler var, kısaca özetle.",
    "chat.example2": "Raporun temel bulgularını kaynaklarıyla birlikte 5 maddede çıkar.",
    "chat.example3": "Bu belgelerde riskler ve açık sorular neler?",
    "chat.example4": "Sözleşmedeki fesih koşulları hangi sayfada geçiyor?",
    "chat.composerLabel": "Mesajın",
    "chat.placeholder": "Bir soru sor…",
    "chat.placeholderScoped": "Seçili belgelere sor…",
    "chat.send": "Gönder",
    "chat.attach": "PDF ekle",
    "chat.removeAttachment": "Eki kaldır",
    "chat.hint": "Enter gönderir, Shift+Enter yeni satır",
    "chat.thinking": "Agenith çalışıyor",
    "chat.you": "Sen",
    "chat.assistant": "Agenith",
    "chat.copy": "Yanıtı kopyala",
    "chat.copied": "Kopyalandı",
    "chat.retry": "Tekrar dene",
    "chat.sources": "Kaynaklar",
    "chat.page": "s. {page}",
    "chat.score": "Uygunluk {score}",
    "chat.steps": "Agent adımları",
    "chat.stepsCount": "{n} adım",
    "chat.stepOk": "Başarılı",
    "chat.stepFail": "Başarısız",
    "chat.noArgs": "parametresiz",
    "chat.loadFailed": "Sohbet yüklenemedi.",
    "chat.notFound": "Bu sohbet bulunamadı.",
    "chat.ingested": "{name} kütüphaneye eklendi.",
    "chat.newAnswer": "Yeni yanıt geldi.",
    "chat.citationLabel": "Kaynak {n}",
    "chat.pdfOnly": "Yalnızca PDF dosyaları eklenebilir.",
    "chat.tooLarge": "Dosya 20 MB sınırını aşıyor.",

    "scope.all": "Tüm kütüphane",
    "scope.some": "{n} belge",
    "scope.attachment": "Ekli PDF",
    "scope.clear": "Kapsamı temizle",
    "scope.label": "Soru kapsamı",

    "docs.title": "Belgeler",
    "docs.toggle": "Belge panelini aç/kapat",
    "docs.close": "Belge panelini kapat",
    "docs.drop": "PDF'i buraya bırak",
    "docs.dropOr": "ya da seçmek için tıkla",
    "docs.limit": "PDF, en fazla 20 MB",
    "docs.uploading": "Yükleniyor {pct}%",
    "docs.processing": "İşleniyor…",
    "docs.uploaded": "{name} yüklendi.",
    "docs.empty": "Kütüphane boş. Bir PDF yüklediğinde Agenith onu sayfa sayfa indeksler.",
    "docs.pages": "{n} sayfa",
    "docs.chunks": "{n} parça",
    "docs.delete": "Belgeyi sil",
    "docs.select": "{name} belgesini kapsama ekle",
    "docs.selectedHint": "Seçili belgeler sonraki sorularda kullanılır.",
    "docs.allHint": "Hiçbiri seçili değilse tüm kütüphanede aranır.",
    "docs.clearSelection": "Seçimi temizle",
    "docs.loadFailed": "Belgeler yüklenemedi.",
    "docs.deleted": "{name} silindi.",
    "docs.count": "{n} belge",

    "confirm.cancel": "Vazgeç",
    "confirm.delete": "Sil",
    "confirm.deleteChat": "“{title}” sohbeti kalıcı olarak silinsin mi?",
    "confirm.deleteDoc": "“{name}” kütüphaneden kalıcı olarak silinsin mi? Bu belgeye dayanan eski yanıtlar değişmez.",
    "confirm.deleteChatTitle": "Sohbeti sil",
    "confirm.deleteDocTitle": "Belgeyi sil",

    "error.network": "Sunucuya ulaşılamadı. Bağlantını kontrol edip tekrar dene.",
    "error.generic": "İstek tamamlanamadı ({status}).",
    "error.copy": "Panoya kopyalanamadı.",
    "toast.dismiss": "Bildirimi kapat",

    "time.now": "şimdi",
    "time.secondsShort": "sn",

    "tool.search_documents": "Belgelerde arama",
    "tool.document_analysis": "Belge analizi",
    "tool.list_documents": "Belgeleri listeleme",
  },
  en: {
    "meta.description": "A modular AI agent that answers questions about your documents, cites its sources and shows its steps.",
    "brand.tagline": "Documents and agent workspace",

    "auth.title": "Ask your documents. Get answers with sources.",
    "auth.lede": "Agenith searches your PDF library, finds the relevant pages and shows which source every answer relies on.",
    "auth.specimen1": "The report states that operating costs fell 12% in the third quarter",
    "auth.specimen2": ", yet supply risks remain an open question",
    "auth.specimenPage1": "p. 14",
    "auth.specimenPage2": "p. 3",
    "auth.point1": "Page-level citations",
    "auth.point2": "Hybrid search with reranking",
    "auth.point3": "An agent that shows each step",
    "auth.login": "Sign in",
    "auth.register": "Create account",
    "auth.email": "Email",
    "auth.password": "Password",
    "auth.passwordHint": "At least 12 characters",
    "auth.submitLogin": "Sign in",
    "auth.submitRegister": "Create account",
    "auth.working": "Please wait…",
    "auth.emailInvalid": "Enter a valid email address.",
    "auth.passwordShort": "Password must be at least 12 characters.",
    "auth.passwordRequired": "Enter your password.",
    "auth.invalidCredentials": "Email or password is incorrect.",
    "auth.failed": "Could not sign in.",
    "auth.sessionExpired": "Your session expired. Sign in again.",

    "nav.newChat": "New chat",
    "nav.history": "Chats",
    "nav.emptyHistory": "No chats yet. Your first question will appear here.",
    "nav.delete": "Delete chat",
    "nav.openMenu": "Open menu",
    "nav.closeMenu": "Close menu",
    "nav.logout": "Sign out",
    "nav.theme": "Switch theme",
    "nav.themeLight": "Light theme",
    "nav.themeDark": "Dark theme",
    "nav.language": "Language",
    "nav.loadFailed": "Could not load chats.",

    "chat.untitled": "New chat",
    "chat.emptyTitle": "What do you want to find out?",
    "chat.emptyLede": "Ask about the documents in your library, or attach a PDF and talk about it directly. Answers come with numbered sources.",
    "chat.example1": "Which documents are in my library? Summarise them briefly.",
    "chat.example2": "List the report's key findings in 5 points, with sources.",
    "chat.example3": "What risks and open questions do these documents raise?",
    "chat.example4": "On which page does the contract describe termination?",
    "chat.composerLabel": "Your message",
    "chat.placeholder": "Ask a question…",
    "chat.placeholderScoped": "Ask the selected documents…",
    "chat.send": "Send",
    "chat.attach": "Attach PDF",
    "chat.removeAttachment": "Remove attachment",
    "chat.hint": "Enter to send, Shift+Enter for a new line",
    "chat.thinking": "Agenith is working",
    "chat.you": "You",
    "chat.assistant": "Agenith",
    "chat.copy": "Copy answer",
    "chat.copied": "Copied",
    "chat.retry": "Try again",
    "chat.sources": "Sources",
    "chat.page": "p. {page}",
    "chat.score": "Relevance {score}",
    "chat.steps": "Agent steps",
    "chat.stepsCount": "{n} steps",
    "chat.stepOk": "Succeeded",
    "chat.stepFail": "Failed",
    "chat.noArgs": "no arguments",
    "chat.loadFailed": "Could not load the chat.",
    "chat.notFound": "This chat was not found.",
    "chat.ingested": "{name} was added to the library.",
    "chat.newAnswer": "New answer received.",
    "chat.citationLabel": "Source {n}",
    "chat.pdfOnly": "Only PDF files can be attached.",
    "chat.tooLarge": "The file exceeds the 20 MB limit.",

    "scope.all": "Whole library",
    "scope.some": "{n} documents",
    "scope.attachment": "Attached PDF",
    "scope.clear": "Clear scope",
    "scope.label": "Question scope",

    "docs.title": "Documents",
    "docs.toggle": "Toggle documents panel",
    "docs.close": "Close documents panel",
    "docs.drop": "Drop a PDF here",
    "docs.dropOr": "or click to choose",
    "docs.limit": "PDF, up to 20 MB",
    "docs.uploading": "Uploading {pct}%",
    "docs.processing": "Processing…",
    "docs.uploaded": "{name} uploaded.",
    "docs.empty": "Your library is empty. Upload a PDF and Agenith indexes it page by page.",
    "docs.pages": "{n} pages",
    "docs.chunks": "{n} chunks",
    "docs.delete": "Delete document",
    "docs.select": "Add {name} to the scope",
    "docs.selectedHint": "Selected documents are used for the next questions.",
    "docs.allHint": "With nothing selected, the whole library is searched.",
    "docs.clearSelection": "Clear selection",
    "docs.loadFailed": "Could not load documents.",
    "docs.deleted": "{name} deleted.",
    "docs.count": "{n} documents",

    "confirm.cancel": "Cancel",
    "confirm.delete": "Delete",
    "confirm.deleteChat": "Delete the chat “{title}” permanently?",
    "confirm.deleteDoc": "Delete “{name}” from the library permanently? Earlier answers that cite it stay unchanged.",
    "confirm.deleteChatTitle": "Delete chat",
    "confirm.deleteDocTitle": "Delete document",

    "error.network": "Could not reach the server. Check your connection and try again.",
    "error.generic": "The request failed ({status}).",
    "error.copy": "Could not copy to the clipboard.",
    "toast.dismiss": "Dismiss notification",

    "time.now": "just now",
    "time.secondsShort": "s",

    "tool.search_documents": "Document search",
    "tool.document_analysis": "Document analysis",
    "tool.list_documents": "List documents",
  },
};

const LANG_KEY = "agenith_lang";
const listeners = new Set();

function initialLang() {
  const saved = localStorage.getItem(LANG_KEY);
  if (saved && STRINGS[saved]) return saved;
  return "tr";
}

let lang = initialLang();

export const LANGUAGES = Object.keys(STRINGS);

export function getLang() {
  return lang;
}

export function setLang(next) {
  if (!STRINGS[next] || next === lang) return;
  lang = next;
  localStorage.setItem(LANG_KEY, next);
  applyStaticStrings();
  listeners.forEach((fn) => fn(next));
}

export function onLangChange(fn) {
  listeners.add(fn);
}

export function t(key, vars = {}) {
  const template = STRINGS[lang][key] ?? STRINGS.tr[key] ?? key;
  return template.replace(/\{(\w+)\}/g, (_, name) => (name in vars ? String(vars[name]) : `{${name}}`));
}

/** Fills elements marked with data-i18n, data-i18n-placeholder, data-i18n-label, data-i18n-title. */
export function applyStaticStrings(root = document) {
  document.documentElement.lang = lang;
  root.querySelectorAll("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
  root.querySelectorAll("[data-i18n-placeholder]").forEach((el) => { el.placeholder = t(el.dataset.i18nPlaceholder); });
  root.querySelectorAll("[data-i18n-label]").forEach((el) => { el.setAttribute("aria-label", t(el.dataset.i18nLabel)); });
  root.querySelectorAll("[data-i18n-title]").forEach((el) => { el.title = t(el.dataset.i18nTitle); });
  const meta = document.querySelector('meta[name="description"]');
  if (meta) meta.content = t("meta.description");
}

const UNITS = [
  ["year", 31536000], ["month", 2592000], ["week", 604800],
  ["day", 86400], ["hour", 3600], ["minute", 60],
];

/** Backend timestamps may be naive ISO strings; treat those as UTC. */
function parseDate(iso) {
  if (typeof iso === "string" && /^\d{4}-\d{2}-\d{2}T[\d:.]+$/.test(iso)) return new Date(`${iso}Z`);
  return new Date(iso);
}

export function relativeTime(iso) {
  const date = parseDate(iso);
  if (Number.isNaN(date.getTime())) return "";
  const seconds = (date.getTime() - Date.now()) / 1000;
  if (Math.abs(seconds) < 45) return t("time.now");
  const rtf = new Intl.RelativeTimeFormat(lang, { numeric: "auto" });
  for (const [unit, size] of UNITS) {
    if (Math.abs(seconds) >= size || unit === "minute") {
      return rtf.format(Math.round(seconds / size), unit);
    }
  }
  return "";
}

export function formatDate(iso) {
  const date = parseDate(iso);
  if (Number.isNaN(date.getTime())) return "";
  return new Intl.DateTimeFormat(lang, { day: "numeric", month: "short", year: "numeric" }).format(date);
}

export function formatBytes(bytes) {
  const n = Number(bytes) || 0;
  const fmt = new Intl.NumberFormat(lang, { maximumFractionDigits: 1 });
  if (n < 1024) return `${fmt.format(n)} B`;
  if (n < 1024 * 1024) return `${fmt.format(n / 1024)} KB`;
  return `${fmt.format(n / (1024 * 1024))} MB`;
}
