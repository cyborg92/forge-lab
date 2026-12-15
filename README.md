# Forge Lab

**Where knowledge meets intelligence.** A private, model-neutral AI workspace: chat with local or external models through one experience, keep your conversations, and get answers grounded in your own documents, with citations, on your own machine first.

## Principles

- **Private by default.** Local models first. Content leaves the device only to a provider you select, and every answer shows where it was processed.
- **Any model, one experience.** The client never knows which provider answered; adapters in the backend do.
- **Grounded or honest.** Knowledge answers cite the exact passage, or say the documents don't support an answer.
- **Visible state.** Streaming, processing and failures are shown and explained.

## Status

| Area | Status |
|---|---|
| Web client shell (sidebar, navbar, theme, shared UI) | **Built** |
| CI: lint, unit tests, production build | **Built** |
| Architecture, decision records, API conventions, threat model | **Built** (documentation) |
| Streamed chat with local models (Ollama), stop, model picker | Designed |
| Persistent conversations, regenerate, edit, search, export | Designed |
| Document upload and processing | Designed |
| Cited answers from your documents | Designed |
| External providers (OpenAI-compatible) with locality indicators | Designed |
| Desktop app | Designed |

## Architecture at a glance

```text
Angular (CSR) ──HTTP + SSE──▶ FastAPI (modular monolith) ──▶ PostgreSQL + pgvector
                                     ├──▶ Ollama (on device)
                                     └─ ─▶ External provider (only when selected)
```

See [ARCHITECTURE.md](docs/architecture/ARCHITECTURE.md) and the [decision records](docs/adr/README.md).

## Repository layout

```text
apps/web/              Angular client
apps/api/              FastAPI backend (designed)
docs/
  architecture/        system design
  adr/                 architecture decision records
  api/                 API and streaming conventions
  threat-model/        assets, trust boundaries, mitigations
  product/             product scope and feature catalogue
.github/workflows/     CI
```

## Getting started (web client)

Requirements: Node.js 22 and npm.

```bash
cd apps/web
npm ci
npm start            # http://localhost:4200 (or `make web-dev` from the repo root)
npm run lint
npx ng test --watch=false
npm run build:prod
```

The backend and the local model runtime are not part of the repository yet. When they are, Forge Lab will connect to a user-installed [Ollama](https://ollama.com) on `127.0.0.1:11434`.

## Documentation

| Document | Contents |
|---|---|
| [Architecture](docs/architecture/ARCHITECTURE.md) | Components, request flows, data model, failure modes |
| [Decision records](docs/adr/README.md) | Why each major choice was made, and when to revisit it |
| [API conventions](docs/api/API_CONVENTIONS.md) | Paths, errors, SSE events, pagination |
| [Threat model](docs/threat-model/THREAT_MODEL.md) | Assets, actors, threats, mitigation status |
| [Product scope](docs/product/PRODUCT.md) | Vision, release scope, feature catalogue |
