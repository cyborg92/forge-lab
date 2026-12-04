# 0005. Python and FastAPI backend

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
The backend is mostly AI integration: streaming model calls, document parsing, embeddings, retrieval and evaluation. Python has the strongest ecosystem for those, and the model runtimes expose HTTP APIs.

## Decision
Python 3.12+ with FastAPI, Pydantic v2, async httpx (one shared client per lifespan, explicit timeouts), uv for environments and dependencies, ruff for lint and format, and pytest for tests. The OpenAPI schema generates the TypeScript client in `packages/api-contracts`.

## Consequences
- Async I/O suits long-lived streams. Blocking work (PDF parsing) must run off the event loop or in the worker.
- Request and response models double as the API contract and the generated client.
- Two languages and two toolchains in one repository.

## Alternatives considered
**Node (NestJS or Fastify):** one language with the client, but a weaker document and ML ecosystem. **Go:** strong streaming and packaging, weak AI libraries.

## Revisit when
A packaging constraint (desktop bundle size or startup time) makes a Python runtime impractical.
