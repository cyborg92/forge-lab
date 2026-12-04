# 0004. No micro-frontends

- Status: Accepted
- Date: 2026-12-04
- Implemented: Partly (`core/`, `features/`, `shared/` structure in place; no features yet)

## Context
Micro-frontends solve organizational scaling: several autonomous teams, independent deployments, separate ownership, or a gradual framework migration. Forge Lab has one product, one team and one release lifecycle.

## Decision
A single Angular application with modular boundaries. Each feature (`chat`, `conversations`, `documents`, `knowledge`, `models`, `settings`) is lazy-loaded, exposes a small public API, and does not import other features. Shared code lives in `shared/`; cross-cutting services live in `core/`.

## Consequences
- None of the micro-frontend costs: duplicated dependencies, shared-state and routing problems, design-system version skew, cross-app authentication, or integration-test overhead.
- Feature isolation depends on lint rules and review, not on deployment units.

## Alternatives considered
**Module Federation or native federation per feature area:** rejected for the reasons above.

## Revisit when
Independently owned and deployed product domains emerge.
