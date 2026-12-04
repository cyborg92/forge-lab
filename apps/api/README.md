# Forge Lab API

FastAPI backend (modular monolith). Status: **Designed**; the folders exist, the code does not yet.

```text
app/
  shared/       errors (problem+json), request ID, logging
  health/       GET /api/v1/health
  models/       GET /api/v1/models
  chat/         chat endpoints, chat service, SSE framing
  providers/    ModelProvider protocol and adapters
    ollama/
tests/
```

## Setup

Requires [uv](https://docs.astral.sh/uv/). It installs the pinned Python (`.python-version`) and the exact dependencies from `uv.lock`.

```bash
cd apps/api
uv sync --locked          # creates .venv from uv.lock
uv run ruff check .       # lint
uv run ruff format .      # format
uv run pytest             # tests
```

From the repository root the same commands are `make api-install`, `make api-lint`, `make api-format` and `make api-test`.

Add a runtime dependency with `uv add <package>` and a development one with `uv add --dev <package>`; both update `pyproject.toml` and `uv.lock`, and both files are committed.

See `docs/architecture/ARCHITECTURE.md` (section 4.2) for module rules and `docs/api/API_CONVENTIONS.md` for the API contract.
