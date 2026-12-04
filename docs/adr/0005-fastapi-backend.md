# 0005. Python and FastAPI backend

- Status: Accepted
- Date: 2026-12-04 (dependency management revised 2026-12-05)
- Implemented: Partly. `apps/api/` has the module skeleton and pinned `requirements.txt`; no application code yet.

## Context
The backend is mostly AI integration: streaming model calls, document parsing, embeddings, retrieval and evaluation. Python has the strongest ecosystem for those, and the model runtimes expose HTTP APIs.

A shipped product also needs reproducible builds: the same source must produce the same dependency set on a developer machine, in CI and in a container image.

## Decision
Python 3.12 or newer with FastAPI, Pydantic v2, async httpx (one shared client per lifespan, explicit timeouts), and pytest and ruff for tests and lint. The OpenAPI schema generates the TypeScript client in `packages/api-contracts`.

**Dependency management, in two steps:**
1. **Now:** a virtual environment with `requirements.txt` (runtime) and `requirements-dev.txt` (tests and lint). Direct dependencies are pinned; transitive ones are not.
2. **Before the first container image or release:** `pyproject.toml` with `uv.lock`, using uv as a build and development tool. The lockfile pins every dependency with hashes; CI and Docker install from it (`uv sync --frozen`). uv is not shipped to users and is not a runtime dependency. `requirements.txt` can still be exported from the lock for tools that expect it.

The core install stays small (FastAPI, httpx, Pydantic). Heavier libraries, such as document parsing, go behind optional extras so that lighter distributions (see [ADR 0014](0014-deployment-targets-and-packaging.md)) do not carry them.

## Consequences
- Async I/O suits long-lived streams. Blocking work (PDF parsing) must run off the event loop or in the worker.
- Request and response models double as the API contract and the generated client.
- Two languages and two toolchains in one repository.
- Until the lockfile exists, two builds can resolve different transitive versions. This is acceptable for local development and must be closed before the first release.

## Alternatives considered
**pip with `pip-compile`:** also yields a locked file, with slower tooling and no Python-version management. **Poetry:** a mature lockfile workflow; uv is faster and simpler for this repository's needs. **Node (NestJS or Fastify):** one language with the client, but a weaker document and ML ecosystem. **Go:** strong streaming and packaging, weak AI libraries.

## Revisit when
A packaging constraint (desktop bundle size or startup time) makes a Python runtime impractical, or uv stops being maintained or fit for CI.
