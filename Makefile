# Root commands. Run them from the repository root.
# web-* targets belong to apps/web, api-* targets to apps/api. The unprefixed
# install, lint, format and test run both apps.

WEB := apps/web
API := apps/api

.PHONY: install lint format test \
	web-install web-dev web-lint web-format web-test web-build \
	api-install api-dev api-lint api-format api-test

install: web-install api-install
lint: web-lint api-lint
format: web-format api-format
test: web-test api-test

# --- Web (npm) ---

web-install:
	cd $(WEB) && npm ci

web-dev:
	cd $(WEB) && npm start

web-lint:
	cd $(WEB) && npm run lint

web-format:
	cd $(WEB) && npm run format

web-test:
	cd $(WEB) && npx ng test --watch=false

web-build:
	cd $(WEB) && npm run build:prod

# --- API (uv): creates and manages apps/api/.venv ---

api-install:
	cd $(API) && uv sync --locked

api-dev:
	cd $(API) && uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

api-lint:
	cd $(API) && uv run ruff check .

api-format:
	cd $(API) && uv run ruff format .

api-test:
	cd $(API) && uv run pytest
