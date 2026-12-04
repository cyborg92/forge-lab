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

```bash
cd apps/api
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```

See `docs/architecture/ARCHITECTURE.md` (section 4.2) for module rules and `docs/api/API_CONVENTIONS.md` for the API contract.
