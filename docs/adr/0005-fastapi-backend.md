# 0005. Python and FastAPI backend

- Status: Accepted
- Date: 2026-12-04 (dependency management revised 2026-12-05)
- Implemented: Partly. `apps/api/` has the module skeleton, `pyproject.toml` and `uv.lock`, and CI installs from the lock; no application code yet.

## Context
The backend is mostly AI integration: streaming model calls, document parsing, embeddings, retrieval and evaluation. Python has the strongest ecosystem for those, and the model runtimes expose HTTP APIs.

A shipped product also needs reproducible builds: the same source must produce the same dependency set on a developer machine, in CI and in a container image.

## Decision
Python 3.12 or newer with FastAPI, Pydantic v2, async httpx2 (one shared client per lifespan, explicit timeouts), and pytest and ruff for tests and lint. The OpenAPI schema generates the TypeScript client in `packages/api-contracts`.

**Dependency management:** `pyproject.toml` declares the dependencies (lower bounds) and the tool configuration for pytest and ruff; `uv.lock` pins every dependency, with hashes. uv is the development and build tool: developers run `uv sync --locked`, and CI installs the same way, which fails if the two files disagree. The Python version is pinned in `.python-version`, and `requires-python` states the supported floor. uv is not a runtime dependency and is not shipped to users. A `requirements.txt` can be exported from the lock for tools that expect one (`uv export`).

The core install stays small (FastAPI, httpx2, Pydantic). Heavier libraries, such as document parsing, go behind optional extras so that lighter distributions (see [ADR 0014](0014-deployment-targets-and-packaging.md)) do not carry them.

## Consequences
- Async I/O suits long-lived streams. Blocking work (PDF parsing) must run off the event loop or in the worker.
- Request and response models double as the API contract and the generated client.
- Two languages and two toolchains in one repository.
- Builds are reproducible: the lock fixes every transitive version. Upgrading is a deliberate change (`uv lock --upgrade`) reviewed in the diff.
- Contributors need uv installed.

## Alternatives considered
**pip with a venv and `requirements.txt`:** workable, but without a lock only direct dependencies are pinned. **pip with `pip-compile`:** also yields a locked file, with slower tooling and no Python-version management. **Poetry:** a mature lockfile workflow; uv is faster and simpler for this repository's needs. **Node (NestJS or Fastify):** one language with the client, but a weaker document and ML ecosystem. **Go:** strong streaming and packaging, weak AI libraries.

## Revisit when
A packaging constraint (desktop bundle size or startup time) makes a Python runtime impractical, or uv stops being maintained or fit for CI.
