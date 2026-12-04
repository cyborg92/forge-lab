# Forge Lab: Architecture

> Status words: **Built** describes code in the repository today; **Designed** describes the target and is not implemented yet. Decisions and their reasons are in [`docs/adr/`](../adr/README.md).

## 1. Purpose and scope

Forge Lab is a privacy-first, model-neutral AI chat and knowledge workspace that runs on the user's machine. It lets a person:

1. Chat with a locally running model, with streamed answers that can be stopped.
2. Keep, search, branch and export conversations.
3. Upload documents and ask questions answered **from those documents, with citations**, or be told the documents do not support an answer.
4. Choose between local models and, optionally, external providers, always seeing where a message is processed.

**Non-goals for the first releases:** multi-user hosting, multi-tenancy, payments, mobile apps, model training or fine-tuning, autonomous agents, and micro-frontends.

## 2. Principles

| Principle | Meaning in this system |
|---|---|
| **Privacy invariant** | Conversation and document content leave the machine only to a provider the user selected for that message. No telemetry, analytics, CDN scripts or remote fonts ([ADR 0013](../adr/0013-privacy-invariant.md)). |
| **Model-neutral client** | The web client speaks one event contract; only backend adapters know which provider answered ([ADR 0008](../adr/0008-provider-abstraction.md)). |
| **Grounded or honest** | Knowledge answers cite the exact supporting passage, mapped by code; when evidence is missing, the answer says so. |
| **Boundaries before services** | One deployable backend with strict internal modules ([ADR 0001](../adr/0001-modular-monolith.md)). |
| **Deterministic where possible** | Fixed workflows for known sequences; model-driven control only where it is justified. |

## 3. System context

```mermaid
flowchart LR
    U[User] --> WEB[Forge Lab web client<br/>Angular, in the browser or desktop shell]
    WEB -->|HTTP + SSE, 127.0.0.1| API[Forge Lab API<br/>FastAPI]
    API --> DB[(PostgreSQL + pgvector)]
    API --> FS[(Local file storage)]
    API -->|on device| OLL[Ollama runtime]
    API -.->|only if the user selects it| EXT[External model provider<br/>OpenAI-compatible]
    API -.designed.-> Q[(Redis)] -.-> WK[Ingestion worker]
    WK -.-> DB
    WK -.-> OLL
```

The dotted external edge is the only path by which content can leave the device, and it exists only after the user configures a provider and selects one of its models.

## 4. Components

### 4.1 Containers

| Container | Responsibility | State |
|---|---|---|
| Web client (`apps/web`) | All UI: shell, chat, conversations, documents, knowledge, settings. Holds no provider logic or URLs. | **Built:** shell, sidebar, navbar, shared button, theme. Features **designed**. |
| API (`apps/api`) | HTTP and SSE endpoints, validation, the chat service, the context policy, provider adapters, ingestion, retrieval. | Designed |
| PostgreSQL + pgvector | Conversations, messages, providers, documents, chunks and embeddings. | Designed |
| Local file storage | Uploaded originals under a data directory, stored under random names. | Designed |
| Ollama | Local chat and embedding models. Installed by the user in the first releases ([ADR 0009](../adr/0009-local-model-runtime.md)). | External dependency |
| Redis + worker | Background ingestion with retries ([ADR 0011](../adr/0011-background-processing.md)). | Designed |

### 4.2 Backend modules (modular monolith)

```text
apps/api/app/
├── main.py            # app factory, lifespan (shared HTTP client, DB engine)
├── config.py          # typed settings; the only reader of the environment
├── shared/            # errors (problem+json), request ID, logging, pagination
├── health/            # GET /health
├── providers/         # ModelProvider protocol, normalized events, registry, locality
│   ├── ollama/
│   └── openai_compatible/   # designed
├── models/            # GET /models: aggregate model lists and readiness
├── chat/              # stream endpoint, chat service, context policy, SSE framing
├── conversations/     # designed: CRUD, search, export
├── documents/         # designed: upload, validation, state machine, extraction
└── knowledge/         # designed: chunking, embeddings, retrieval, citations
```

Rules: a module exposes a service interface; routes call services, never another module's repository; `providers/` is the only module that makes outbound model calls; nothing outside `config.py` reads environment variables.

### 4.3 Frontend structure

```text
src/app/
├── core/       # layout (Built), api/ (stream + HTTP services), errors, configuration
├── features/   # chat, conversations, documents, knowledge, models, settings: each lazy-loaded
└── shared/     # ui/ (Built: app-button), directives, pipes, utils
```

- Features are lazy routes and expose a small public surface; features do not import each other.
- State is held in signals; server state lives in feature-level services, and components stay presentational where possible.
- `core/api/chat-stream.service.ts` (designed) wraps `fetch` and a `ReadableStream` in an `Observable<ChatEvent>`. Unsubscribing aborts the request. `EventSource` is not used because it cannot send a POST body. HttpClient interceptors do not apply to raw `fetch`, so this service attaches the request ID and maps errors itself.
- Model output is rendered as sanitized Markdown, never as raw HTML.

## 5. Request flows

### 5.1 Streamed chat and cancellation (designed)

```mermaid
sequenceDiagram
    participant W as Web client
    participant A as API (chat service)
    participant P as Provider adapter
    participant M as Model runtime
    W->>A: POST /api/v1/chat/stream {modelRef, messages}
    A->>A: validate, assign requestId, resolve provider, privacy check
    A->>P: stream_chat(request)
    P->>M: streaming request
    A-->>W: 200 text/event-stream
    A-->>W: event: response.started
    loop tokens
        M-->>P: chunk
        P-->>A: content.delta
        A-->>W: event: content.delta
    end
    M-->>P: done (+ usage)
    A-->>W: event: usage.completed
    A-->>W: event: response.completed
    Note over W,M: Cancel: the client aborts the fetch → the server detects the disconnect →<br/>the generator is cancelled → the adapter closes the upstream stream → the model stops
```

- Errors **before** streaming starts are problem+json with the right HTTP status (for example 503 `MODEL_UNAVAILABLE`).
- Errors **after** the first byte arrive as a `response.failed` event, because the status line is already sent.
- A heartbeat comment keeps idle connections alive while a model loads.
- A connect timeout and a read timeout bound each upstream call; the first-token wait is reported separately from total duration.

### 5.2 Model listing and readiness (designed)

`GET /api/v1/models` asks every enabled provider for its models, in parallel and with a short timeout, and returns each model with `provider`, `locality`, `available`, and known capabilities (context window, vision, tools). A provider that does not answer is reported as unavailable rather than failing the request. The client's status indicator reflects **runtime readiness**, not browser connectivity.

### 5.3 Persisted conversation turn (designed)

1. Persist the user message (`completed`) and an assistant message (`pending`, with `parent_message_id`).
2. Build the context with the **context policy**: system and conversation instructions, an optional summary, then the most recent messages that fit the model's token budget. Record what was dropped.
3. Stream. The assistant message moves through `streaming` to `completed`, `cancelled` or `failed`.
4. On startup, any message left in `streaming` becomes `failed` with code `INTERRUPTED`.

Regenerate and edit create a sibling message under the same parent; the client shows one path through the tree.

### 5.4 Document ingestion (designed)

```text
UPLOADED → VALIDATING → EXTRACTING → READY_FOR_INDEXING → INDEXING → READY
     \           \            \                \               \
      └───────────┴────────────┴────────────────┴───────────────┴──→ FAILED (code, message)
```

Transitions are a table in code. Validation: an allow-listed media type confirmed by magic number, a size cap, a sanitized display name, and a parser timeout. A SHA-256 checksum makes duplicate uploads idempotent. Extraction keeps page numbers and heading paths so citations can point to them. Processing runs in-process first and moves to a worker later without changing the state machine.

### 5.5 Grounded answer (designed)

```text
question → embed (local) → top-k chunks from pgvector (filtered to the selected knowledge sources)
        → labelled context ([Source N]) + grounding rules (retrieved text is data, not instructions)
        → structured reply {status: answered | insufficient_evidence, answer}
        → citations mapped from [Source N] labels to chunk IDs by code
        → events: citation.added …, content.delta …, response.completed
```

Model-written metadata is never trusted for citations. `insufficient_evidence` is the model's own report, not a verified grounding check; retrieval and generation quality are measured separately on a labelled evaluation set.

### 5.6 Provider selection and egress (designed)

Each provider has a **locality**: `on_device` (loopback), `local_network` (private address range), or `external`. It is derived from the base URL and shown as a badge on every model. The chat service sends content only to the provider bound to the message. Secondary calls (auto-titles, summaries) use the same provider. Embeddings use a local model unless the user changes that setting explicitly. The first time a conversation sends content to an `external` provider, the client asks for confirmation and states that the conversation history goes too.

## 6. Data model (designed)

```text
Conversation   id, title, instructions, default_model_ref, created_at, updated_at, archived_at
Message        id, conversation_id, parent_message_id, role, content, status
               (pending|streaming|completed|cancelled|failed), provider_id, model_id,
               input_tokens, output_tokens, error_code, created_at, completed_at
Provider       id, kind (ollama|openai_compatible), display_name, base_url,
               locality (on_device|local_network|external), credential_ref, enabled, created_at
Document       id, original_name, media_type, size_bytes, checksum, storage_path, status,
               page_count, failure_code, failure_message, created_at, updated_at
DocumentChunk  id, document_id, chunk_index, content, page_number, heading_path,
               token_count, embedding (vector), embedding_model, created_at
```

`embedding_model` is stored per chunk because vectors from different models are not comparable; changing the embedding model means re-indexing.

## 7. Key decisions

| ADR | Decision | Main trade-off |
|---|---|---|
| [0001](../adr/0001-modular-monolith.md) | Modular monolith | Discipline instead of physical boundaries |
| [0002](../adr/0002-monorepo-plain-folders.md) | One repository, plain folders, no Nx or Turborepo | No affected-build graph |
| [0003](../adr/0003-angular-csr.md) | Angular with client-side rendering | No SEO or first-paint benefit, which a local app does not need |
| [0004](../adr/0004-no-micro-frontends.md) | No micro-frontends | One release train for all features |
| [0005](../adr/0005-fastapi-backend.md) | Python and FastAPI backend | Two languages in one repository |
| [0006](../adr/0006-postgresql-pgvector.md) | PostgreSQL with pgvector | A heavy dependency for a desktop build |
| [0007](../adr/0007-sse-streaming.md) | Server-Sent Events over POST, read with `fetch` | One-way only; custom client parsing |
| [0008](../adr/0008-provider-abstraction.md) | Provider protocol and normalized events; Ollama first | Lowest-common-denominator features unless extended |
| [0009](../adr/0009-local-model-runtime.md) | Detect a user-installed Ollama first; bundling later | An extra setup step for the user |
| [0010](../adr/0010-local-single-user.md) | Local, single user, no login; harden localhost instead | Not shareable without new identity work |
| [0011](../adr/0011-background-processing.md) | In-process jobs first, then Redis and a worker | Lost work on restart until the worker exists |
| [0012](../adr/0012-build-versus-library.md) | Hand-build the seams; use libraries for commodity parts | More code to own at the seams |
| [0013](../adr/0013-privacy-invariant.md) | Privacy invariant enforced in code | Some conveniences are not offered |
| [0014](../adr/0014-deployment-targets-and-packaging.md) | Web first, with portable seams for desktop and mobile | Desktop and mobile need extra implementations behind the seams |

## 8. Failure modes (designed handling)

| Failure | Detection | Handling |
|---|---|---|
| Ollama not running | Connection refused | 503 `MODEL_RUNTIME_UNAVAILABLE`, with how to start it |
| Model not installed | Provider 404 | 404 `MODEL_NOT_FOUND`, with the pull command |
| Slow first token (model loading) | No delta yet | Heartbeats and a "loading model" state; a read timeout only after a configured wait |
| Upstream fails mid-stream | Adapter error | `response.failed` event; the message is saved as `failed` with its partial text |
| Client disconnects | Disconnect or cancellation | Upstream stream closed; the message is saved as `cancelled` |
| API crashes mid-stream | `streaming` rows at startup | Marked `failed` / `INTERRUPTED` |
| Prompt exceeds the context window | Token count against the model's limit | The context policy trims oldest messages first and keeps instructions; never silent provider truncation |
| External provider rate limit | 429 | `PROVIDER_RATE_LIMITED`, with the retry-after if present; no automatic retry storm |
| Malformed structured reply | Schema validation | `response.failed` / `INVALID_MODEL_OUTPUT`; no unvalidated answer is shown |
| Unsupported or disguised file | Magic-number check | `FAILED` / `UNSUPPORTED_TYPE` |
| Extraction hangs | Parser timeout | `FAILED` / `EXTRACTION_TIMEOUT`; can be reprocessed |
| Database unavailable | Connection error | 503 `STORAGE_UNAVAILABLE`; chat without persistence is not attempted silently |

## 9. Security and privacy

Summarized here; full detail in [`THREAT_MODEL.md`](../threat-model/THREAT_MODEL.md).

- The API binds to `127.0.0.1`, with a strict CORS allow-list and a `Host` header check (against DNS rebinding) so other web pages in the same browser cannot drive it.
- Provider keys are encrypted at rest, never returned by the API, never logged, and never kept in browser storage.
- Uploaded documents and retrieved passages are untrusted data and are never treated as instructions.
- Logs carry IDs, sizes, timings and error codes, not message or document content.
- No third-party network calls from the client: fonts and assets are self-hosted.

## 10. Observability (designed)

A request ID on every response and log line, carried into the worker. Per-turn timings: context build, time to first token, generation, total; token usage; retrieval timings and hit IDs; ingestion stage durations; failure counts by code. Structured JSON logs first; OpenTelemetry once more than one process is worth tracing. All observability stays local.

## 11. Production considerations (beyond the local product)

- **Desktop:** a Tauri shell, the OS keychain for secrets, and a decision on bundling a model runtime (ADR 0009). PostgreSQL versus SQLite is reconsidered for the desktop build (ADR 0006).
- **Hosted:** identity and tenancy; document ACLs applied at retrieval time; per-tenant egress policy; managed Postgres and object storage; stateless API instances; queue-based ingestion; rate limits and token budgets.
- **Reliability:** circuit breakers around providers, idempotent ingestion, a dead-job list, and graceful shutdown that drains streams.
- **Governance:** versioned prompts, evaluation gates on prompt or model changes, rollback.

## 12. Open questions

- Persist assistant output incrementally (survives crashes, more writes) or on completion (simpler)?
- Is an explicit cancel endpoint needed once generation can run detached from the HTTP request?
- Will the desktop build keep PostgreSQL, or move to SQLite with a vector extension?
- What is the minimum capability set for a model to appear in the picker (streaming only, or also a known context window)?
