<p align="center">
  <img src="docs/images/agenith-app-light.png" alt="Agenith answering a question with page-level citations, sources and the document library" width="100%" />
</p>

<h1 align="center">Agenith</h1>

<p align="center">
  A modular AI agent that routes each request to the right tool and answers questions about your PDFs<br/>
  with <b>hybrid search (BM25 + FAISS)</b>, <b>LLM reranking</b> and <b>page-level citations</b>.
</p>

<p align="center">
  <a href="https://github.com/bursal0/agenith-agent/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/bursal0/agenith-agent/actions/workflows/ci.yml/badge.svg" /></a>
  <img alt="Python 3.12" src="https://img.shields.io/badge/python-3.12-3776AB" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688" />
  <img alt="Gemini" src="https://img.shields.io/badge/LLM-Gemini-4285F4" />
  <img alt="Tests" src="https://img.shields.io/badge/tests-120%20passing-2ea44f" />
</p>

<p align="center">
  <a href="#features">Features</a> • <a href="#how-it-works">How it works</a> • <a href="#quick-start">Quick start</a> • <a href="#api">API</a> • <a href="#testing">Testing</a>
</p>

## Why Agenith?

Most "chat with your PDF" demos send every message through the same pipeline. Agenith treats the LLM as a **router**: a Brain decides whether a request needs a tool at all, which tool, and with which arguments. An Orchestrator runs a bounded tool-calling loop, and every answer carries the **steps** the agent took and the **sources** it relied on, so you can check its work.

## Features

**Agent core**
- Brain → Orchestrator → Tool Registry with native Gemini function calling.
- Bounded multi-step loop. Tool errors, unknown tools and invalid arguments are fed back to the model as failed steps instead of crashing the request.
- Per-user conversation memory in SQLite. The conversation title is taken from the first question.

**Document intelligence**
- A persistent, per-user **document library**. Each PDF is parsed page by page, chunked without crossing page boundaries, embedded once and stored.
- **Hybrid retrieval**: Okapi BM25, a self-implemented tokenizer aware of Turkish and English, plus FAISS cosine search. The two rankings are fused with Reciprocal Rank Fusion and then **reranked by the LLM**. If reranking fails, the fused order is used.
- Answers cite passages with `[n]` markers that map to the exact file and page. Only the sources the answer actually cites are returned.
- Map-reduce **whole-document analysis** for summaries and reviews.
- Scope questions to selected documents or ask across the whole library.

**Product**
- Web app with no build step: auth, conversation history, chat, document library with drag-and-drop upload, clickable citation chips, source cards, a collapsible agent trace, light and dark themes, Turkish and English, responsive layout.
- Argon2 password hashing and JWT in an HttpOnly cookie. Every query is scoped to the owner, so one user cannot read another user's documents or conversations.
- Docker image with a health check, GitHub Actions CI, and 120 deterministic tests that never call the real API.

<p align="center">
  <img src="docs/images/agenith-app-dark.png" alt="Agenith dark theme" width="100%" />
</p>

<sub>Screenshots show the real interface with sample data.</sub>

## How it works

```mermaid
flowchart TD
    UI[Web UI] -->|POST /ask| API[FastAPI]
    API --> Orchestrator
    Orchestrator <--> Brain
    Brain <-->|native tool calling| Gemini[(Gemini)]
    Orchestrator --> Registry[Tool Registry]
    Registry --> Search[search_documents]
    Registry --> Analysis[document_analysis]
    Registry --> List[list_documents]
    Search --> Hybrid[Hybrid Retriever]
    Hybrid --> BM25[BM25]
    Hybrid --> FAISS[FAISS cosine]
    BM25 --> RRF[Reciprocal Rank Fusion]
    FAISS --> RRF
    RRF --> Rerank[LLM reranker]
    Rerank --> Answer[Cited answer]
    Upload[POST /documents] --> Ingest[Parse pages → chunk → embed]
    Ingest --> DB[(SQLite: documents, chunks, conversations)]
    Hybrid --> DB
    Orchestrator -->|response + sources + steps| API
```

1. **Ingest**: `POST /documents` validates the PDF, extracts text per page, splits it into 1200-character chunks with 200 characters of overlap, embeds them in batches and stores them.
2. **Route**: the Brain sees the user's library and the selected scope, then answers directly or calls a tool.
3. **Retrieve**: BM25 and dense search each produce a ranking; RRF (`k = 60`) merges them; Gemini rescores the top 12 candidates; the top 5 go into the answer prompt.
4. **Answer and trace**: the final text, its cited sources and every tool step are returned and stored with the conversation.

The full design contract lives in [`mdFile/ARCHITECTURE_SPECIFICATION.md`](mdFile/ARCHITECTURE_SPECIFICATION.md).

## Quick start

### With Docker

```bash
cp .env.example .env   # add GEMINI_API_KEY and a random JWT_SECRET_KEY
docker compose up --build
```

### Locally

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env
uvicorn main:app --reload
```

Open <http://127.0.0.1:8000> for the app or <http://127.0.0.1:8000/docs> for the OpenAPI docs.

### Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `GEMINI_API_KEY` | (required) | Gemini API key |
| `JWT_SECRET_KEY` | (required) | At least 32 random characters |
| `MODEL_NAME` | `gemini-2.5-flash` | Chat and reasoning model |
| `EMBEDDING_MODEL_NAME` | `gemini-embedding-001` | Embedding model |
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | `1200` / `200` | Chunking, in characters |
| `TOP_K` / `RERANK_CANDIDATES` | `5` / `12` | Passages in the answer / passages sent to the reranker |
| `ENABLE_LLM_RERANK` | `true` | Turn LLM reranking off to save cost |
| `MAX_UPLOAD_MB` | `20` | Upload limit |
| `UPLOAD_DIR` / `DATABASE_URL` | `data/uploads` / `sqlite:///agenith.db` | Storage |
| `AUTH_COOKIE_SECURE` | `false` | Set to `true` behind HTTPS |

## API

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/auth/register`, `/auth/login`, `/auth/logout` | Cookie-based authentication |
| `GET` | `/auth/me` | Current user |
| `POST` / `GET` / `DELETE` | `/documents`, `/documents/{id}` | Document library |
| `POST` | `/ask` | `message`, optional `session_id`, `document_ids`, `file` → `{response, sources, steps, documents, session_id}` |
| `GET` / `DELETE` | `/conversations`, `/conversations/{session_id}` | History, including sources and steps for each message |
| `GET` | `/health` | Liveness and version |

## Testing

```bash
python run_tests.py -q
```

The suite uses fake LLM and embedding services and real PDFs generated in memory, so it runs in a few seconds and never spends API quota. It covers BM25, RRF, reranker parsing and fallback, chunking, ingestion, ownership isolation, the agent loop, citation renumbering and the HTTP endpoints.

## Project structure

```text
agent/         Brain, Orchestrator, Tool Registry, source collector
api/           FastAPI routers (auth, ask, documents, conversations, health)
config/        Settings and version
database/      SQLAlchemy models and session and migration helpers
memory/        Conversation stores
models/        Pydantic models
prompts/       Prompt builders (routing, search, rerank, analysis)
repositories/  Database access, always scoped to the owner
services/      LLM, embeddings, PDF, chunker, BM25, FAISS, RRF, reranker, hybrid retriever
static/        Web app (vanilla ES modules, no build step)
tests/         Deterministic test suite
tools/         Agent tools
```

## Roadmap

- Streaming responses (SSE) with live agent steps
- OCR for scanned PDFs
- PostgreSQL + pgvector for multi-instance deployments
- Retrieval evaluation set (recall@k, answer faithfulness)
- More tools: web search and tabular data
