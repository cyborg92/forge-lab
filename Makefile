# Root commands. Each target delegates to the app that owns it.
# apps/api is added with Stage 1b; the api targets then join these.

WEB := apps/web

.PHONY: install dev test lint format build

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
