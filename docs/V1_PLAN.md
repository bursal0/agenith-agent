# Agenith v1.0 — Vision and Completion Plan

## Vision

The CV describes Agenith as: *"Modular AI agent framework with tool routing and a
document question-answering system using hybrid search and LLM reranking."*

v1.0 makes that sentence literally true and demo-ready:

1. **Agent core** — Brain → Orchestrator → Tool Registry with native Gemini tool
   calling, bounded loop, per-user memory (already built).
2. **Persistent document library** — PDFs are uploaded once, parsed per page,
   chunked with page metadata, embedded and stored per user.
3. **Hybrid RAG** — BM25 (lexical) + FAISS (dense) fused with Reciprocal Rank
   Fusion, then LLM reranking, answers with numbered page-level citations.
4. **Transparent agent** — every answer returns the tool steps the agent took
   and the sources it used; the UI shows both.
5. **Product-grade web app** — auth screens, conversation history sidebar,
   chat thread, document library, citations, agent trace.
6. **Shippable** — Docker, CI, health check, accurate README, v1.0.0 release.

## API contract (backend ⇄ frontend)

All routes except `/auth/register`, `/auth/login`, `/health` need the auth cookie.

### Auth (existing)
- `POST /auth/register` JSON `{email, password}` → 201 `{id, email, created_at}` + cookie
- `POST /auth/login` JSON `{email, password}` → 200 `{id, email, created_at}` + cookie
- `POST /auth/logout` → 204
- `GET /auth/me` → 200 user | 401

### Health
- `GET /health` → `{"status": "ok", "version": "1.0.0"}`

### Documents (new)
- `POST /documents` multipart `file` (PDF, ≤ 20 MB) → 201 `Document`
- `GET /documents` → `Document[]` (newest first)
- `DELETE /documents/{id}` → 204 (404 if not owned)

`Document = {id: int, filename: str, page_count: int, chunk_count: int, size_bytes: int, created_at: iso}`

### Ask (extended, backward compatible)
`POST /ask` multipart:
- `message` (required), `session_id` (optional)
- `document_ids` (optional, repeatable form field or comma-separated string) — restrict retrieval to these docs; empty = whole library
- `file` (optional PDF) — ingested into the library first, then automatically scoped to that document

Response:
```json
{
  "response": "markdown answer with [1] style citations",
  "session_id": "…",
  "sources": [{"index": 1, "document_id": 3, "filename": "report.pdf", "page": 4, "snippet": "…", "score": 0.81}],
  "steps": [{"tool": "search_documents", "arguments": {"question": "…"}, "success": true, "summary": "5 passages retrieved"}],
  "documents": [{"id": 3, "filename": "report.pdf", "page_count": 12, "chunk_count": 30, "size_bytes": 1234, "created_at": "…"}]
}
```
`documents` lists docs ingested during this request (empty otherwise).

### Conversations (extended)
- `GET /conversations` → `[{session_id, title, created_at, updated_at}]` newest first
- `GET /conversations/{session_id}` → `{session_id, title, created_at, updated_at, messages: [{role, content, created_at, sources: Source[], steps: Step[]}]}`
- `DELETE /conversations/{session_id}` → 204

Conversation title = first user message truncated to 60 chars.

Errors are always `{"detail": "human readable"}` with 400/401/404/413/422/502/500.

## Tools available to the Brain
- `search_documents(question, document_ids?)` — hybrid RAG QA with citations
- `document_analysis(instruction, document_id?)` — whole-document map-reduce analysis
- `list_documents()` — what the user has uploaded
