# 0002. One repository with plain folders

- Status: Accepted
- Date: 2026-12-04
- Implemented: Partly. The web app is at `apps/web/`, with a root `Makefile` and path-filtered CI; `apps/api/` is added with the backend.

## Context
The system has an Angular client and a Python backend that change together: a feature usually touches both, plus the API contract between them.

## Decision
One Git repository:

```text
apps/web        Angular client
apps/api        FastAPI backend
apps/worker     added with background jobs (or a second entry point of apps/api)
packages/       api-contracts (generated TypeScript client), design-tokens
infrastructure/ docker, compose
docs/           architecture, adr, api, threat-model, product
tests/e2e       end-to-end tests
```

Native tooling per app (Angular CLI and npm; uv for Python), a root `Makefile` for common commands, and Docker Compose for local orchestration. No Nx, no Turborepo.

## Consequences
- One pull request per end-to-end feature; the contract and both sides change together.
- No dependency graph or affected-only builds. CI uses `paths:` filters per app instead.
- Turborepo targets JavaScript workspaces and would not help the Python side; Nx would add a second build system on top of the Angular CLI.

## Alternatives considered
**Separate repositories:** coordinated releases and contract drift for no benefit. **Nx:** worthwhile for enforced module boundaries in a large Angular estate, but not justified for one app.

## Revisit when
A component gets an independent release lifecycle or audience (for example a published MCP server or SDK), or CI time grows enough that affected-only builds pay for themselves.
