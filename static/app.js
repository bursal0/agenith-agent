const form = document.querySelector("#ask-form");
const messageInput = document.querySelector("#message");
const fileInput = document.querySelector("#file");
const fileName = document.querySelector("#file-name");
const submitButton = document.querySelector("#submit-button");
const answerPanel = document.querySelector("#answer-panel");
const answer = document.querySelector("#answer");
const status = document.querySelector("#status");
const sessionStorageKey = "agenith_session_id";

let sessionId = localStorage.getItem(sessionStorageKey);
if (!sessionId) {
  sessionId = crypto.randomUUID();
  localStorage.setItem(sessionStorageKey, sessionId);
}

fileInput.addEventListener("change", () => {
  const [file] = fileInput.files;
  fileName.textContent = file ? file.name : "Belge ekle (opsiyonel)";
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const message = messageInput.value.trim();
  if (!message) {
    showError("Lütfen önce bir istek yaz.");
    return;
  }

  const formData = new FormData();
  formData.append("message", message);
  formData.append("session_id", sessionId);
  if (fileInput.files[0]) {
    formData.append("file", fileInput.files[0]);
  }

  setLoading(true);
  answerPanel.hidden = true;

  try {
    const response = await fetch("/ask", { method: "POST", body: formData });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "İstek işlenemedi.");
    }

    if (data.session_id) {
      sessionId = data.session_id;
      localStorage.setItem(sessionStorageKey, sessionId);
    }

    answer.textContent = data.response;
    answerPanel.hidden = false;
    status.textContent = "Yanıt hazır.";
    status.classList.remove("error");
  } catch (error) {
    showError(error.message || "Beklenmeyen bir hata oluştu.");
  } finally {
    setLoading(false);
  }
});

function setLoading(isLoading) {
  submitButton.disabled = isLoading;
  submitButton.innerHTML = isLoading
    ? "<span>Yanıt hazırlanıyor…</span>"
    : "<span>Gönder</span><span aria-hidden=\"true\">↗</span>";
  status.textContent = isLoading ? "Belge ve istek işleniyor…" : status.textContent;
  status.classList.remove("error");
}

function showError(message) {
  answerPanel.hidden = true;
  status.textContent = message;
  status.classList.add("error");
}
