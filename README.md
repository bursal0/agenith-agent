<p align="center">
  <img src="docs/images/agenith-preview.svg" alt="Agenith modular AI agent interface" width="100%" />
</p>

<h1 align="center">Agenith</h1>

<p align="center">
  A modular AI agent framework that understands requests, selects the right tool, and produces grounded responses.
</p>

<p align="center">
  <a href="#features">Features</a> • <a href="#architecture">Architecture</a> • <a href="#quick-start">Quick Start</a> • <a href="#testing">Testing</a>
</p>

## Why Agenith?

Agenith is built around a simple principle: an AI application should not treat every request the same way. Its Brain evaluates the request, decides whether a tool is needed, and delegates execution through an Orchestrator. The current toolset focuses on PDF question answering and whole-document analysis, while the architecture is designed for additional tools.

## Features

- Modular Brain, Orchestrator, and Tool Registry architecture.
- Direct-response flow for general requests.
- PDF question answering with chunking, Gemini embeddings, and FAISS retrieval.
- Whole-document analysis with chunk-level reasoning and final synthesis.
- Multi-step native tool-calling with bounded agent execution.
- SQLite-backed conversation memory isolated per authenticated user.
- SQLite persistence with Argon2 password hashing and JWT authentication.
- HttpOnly-cookie authentication for registration, login, logout, and protected agent requests.
- Authenticated conversation list, detail, and delete endpoints.
- Safe temporary upload lifecycle and structured HTTP error handling.
- Minimal web interface and OpenAPI documentation.
- 54 automated tests that run without consuming Gemini API quota.

## Architecture

```mermaid
flowchart TD
    User[User / Web UI] --> API[FastAPI: POST /ask]
    API --> Context[Context]
    Context --> Orchestrator
    Orchestrator --> Brain
    Brain -->|Direct response| LLM[Gemini]
    Brain -->|Tool decision| Registry[Tool Registry]
    Registry --> PDFQA[PDF QA Tool]
    Registry --> Analysis[Document Analysis Tool]
    PDFQA --> Loader[PDF Loader]
    PDFQA --> Embeddings[Embedding Service]
    Embeddings --> Store[FAISS Vector Store]
    PDFQA --> LLM
    Analysis --> Loader
    Analysis --> LLM
    LLM --> Response[Agent Response]
    Response --> User
```

The complete design contract lives in [`mdFile/ARCHITECTURE_SPECIFICATION.md`](mdFile/ARCHITECTURE_SPECIFICATION.md).

## Tech Stack

Python 3.12 · FastAPI · Gemini · Pydantic · SQLAlchemy · SQLite · Argon2 · JWT · pypdf · FAISS · NumPy · Vanilla JavaScript · pytest

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your Gemini credentials to `.env` (never commit this file):

```text
GEMINI_API_KEY=your_gemini_api_key
EMBEDDING_MODEL_NAME=gemini-embedding-001
JWT_SECRET_KEY=replace_with_a_random_secret_of_at_least_32_characters
```

For production, serve the application over HTTPS and set
`AUTH_COOKIE_SECURE=true` so browsers never send the authentication cookie over
an unencrypted connection.

Run the application:

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000` for the interface or `http://127.0.0.1:8000/docs` for the API documentation.

## Testing

```bash
.venv/bin/python run_tests.py -q
```

The suite uses fake services, so it is fast, deterministic, and does not make real Gemini calls.

## Project Structure

```text
agent/       Brain, routing, orchestration, and tool registry
api/         FastAPI request and response layer
config/      Environment-based settings
core/        Shared abstractions and exceptions
database/    SQLAlchemy models and database lifecycle helpers
memory/      Conversation-state storage
models/      Typed application models
prompts/     Gemini prompt builders
repositories/ Database access layer
services/    LLM, embeddings, PDF, and vector search services
static/      Web interface
tests/       Automated test suite
tools/       Agent tools
```

## Roadmap

- Source citations for PDF answers
- Persistent vector storage
- New agent tools and multi-document workflows
- Conversation-history web interface
- Production deployment
