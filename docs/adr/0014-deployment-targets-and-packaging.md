# 0014. Deployment targets and packaging: web first, with portable seams

- Status: Proposed
- Date: 2026-12-05
- Implemented: Not yet. The web client and the backend skeleton exist; no packaging work has started.

## Context
Forge Lab is expected to reach users in three forms: a website, a desktop application, and later a mobile application. The targets differ in what can run on the device:

- A browser page cannot freely call a backend on `localhost` (mixed content, CORS, and the browser's private-network restrictions), so "a website" means either a backend the user runs themselves or a hosted backend.
- A desktop application can bundle a backend process and a local model runtime.
- A phone cannot run a Python server or Ollama in practice, and iOS does not permit bundled server processes.

Building for all three now would be speculative. Making the first design choices portable is cheap.

## Decision
**Build web first, and keep seams so that the other targets are additions, not rewrites.**

| Concern | Web (local or self-hosted) | Desktop (later) | Mobile (later) |
|---|---|---|---|
| UI | Angular build | The same Angular build in a Tauri shell | The same Angular build in a Capacitor shell |
| Backend | FastAPI, run by the user or in a container | FastAPI frozen into a sidecar process | None on device; connects to a backend on the user's computer, home server or a hosted instance, or uses native on-device inference |
| Database | PostgreSQL with pgvector | SQLite with a vector extension (see [ADR 0006](0006-postgresql-pgvector.md)) | None or a small local store |
| Background jobs | Redis worker ([ADR 0011](0011-background-processing.md)) | In-process | Not applicable |
| Model runtime | Ollama or an external provider ([ADR 0009](0009-local-model-runtime.md)) | Ollama or a bundled runtime | External provider, a computer on the local network (`local_network`), or a native on-device adapter |
| Authentication | None on loopback ([ADR 0010](0010-local-single-user.md)) | A per-install token issued to the shell | Required: the loopback assumption no longer holds |

**Seams to keep from the start:**
1. **Interfaces behind the services:** providers ([ADR 0008](0008-provider-abstraction.md)), repositories for storage, a job runner, and a vector store, each with a server implementation and a lighter local one.
2. **A configurable API base URL** in the web client; no hardcoded `localhost`.
3. **Platform capabilities behind injectable services** in Angular (secure storage, file selection, notifications), so each shell supplies its own.
4. **A generated, versioned API contract** shared by every client.
5. **A small core install.** Heavy dependencies sit behind optional extras; no deep-learning framework is added to the backend.
6. **Streaming that works in a web view.** The SSE-over-`fetch` design ([ADR 0007](0007-sse-streaming.md)) must be checked in the desktop and mobile web views before those shells are committed to.

**Not decided here:** the choice of desktop and mobile shells (Tauri and Capacitor are candidates), and whether a hosted edition will exist. A hosted edition needs identity, tenancy and per-tenant data isolation, and would also change the privacy guarantee, because the host would see message content; it needs its own decision record.

## Consequences
- The first release stays simple: one Angular build, one backend, PostgreSQL.
- The portability work is limited to interfaces and configuration that are inexpensive now and costly to retrofit.
- A desktop build will require a second storage implementation and a packaged backend, which is real work; this record only keeps it possible.
- Mobile is realistic only as a client of a backend running elsewhere, or with native on-device inference that is not Python.

## Alternatives considered
**Separate native apps per platform:** best platform fit, at several times the front-end effort and no reuse of the Angular codebase. **Rewriting the backend in Rust or Go for easier bundling:** lighter binaries, but it gives up the Python AI ecosystem for a problem that does not exist yet. **A hosted-only product:** simplest to ship everywhere, and it removes the main reason for a local-first design.

## Revisit when
The desktop shell work starts, a mobile client is scheduled, or a hosted edition is considered.
