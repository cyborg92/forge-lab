# Root commands. Each target delegates to the app that owns it.

WEB := apps/web
API := apps/api

.PHONY: install dev test lint format build api-install api-lint api-format api-test

install:
	cd $(WEB) && npm ci

dev:
	cd $(WEB) && npm start

test:
	cd $(WEB) && npx ng test --watch=false

lint:
	cd $(WEB) && npm run lint

format:
	cd $(WEB) && npm run format

build:
	cd $(WEB) && npm run build:prod

# --- API (uv): run `uv sync` first; uv creates and manages apps/api/.venv ---

api-install:
	cd $(API) && uv sync --locked

api-lint:
	cd $(API) && uv run ruff check .

api-format:
	cd $(API) && uv run ruff format .

api-test:
	cd $(API) && uv run pytest
