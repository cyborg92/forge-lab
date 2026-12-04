# 0001. Modular monolith

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Forge Lab has one product, one developer, one release cadence and a local deployment target. Its parts (chat, conversations, documents, knowledge, providers) have clear responsibilities but share a database and a lifecycle.

## Decision
Build one backend deployable with strict internal modules (`chat`, `conversations`, `documents`, `knowledge`, `providers`, `models`, `health`, `shared`). Modules interact through service interfaces; only `providers/` makes outbound model calls; routes never reach into another module's persistence.

## Consequences
- One process to run, debug and package, which matters for a desktop target.
- Transactions across modules are ordinary database transactions.
- Boundaries are enforced by convention and review, not the network. Erosion is the main risk, mitigated by the module rules in `ARCHITECTURE.md` §4.2.
- The ingestion worker (ADR 0011) is a second process running the same codebase, not a separate service.

## Alternatives considered
**Microservices:** independent scaling and deployment that nothing here needs yet, at the cost of network failure modes, distributed transactions and packaging pain.

## Revisit when
A module needs an independent release cycle, a different scaling profile (for example GPU-bound embedding at hosted scale), or a separate owner.
