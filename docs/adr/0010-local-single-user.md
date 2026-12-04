# 0010. Local, single user, no login; harden localhost

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
The first releases run on one person's machine. A login screen protects nothing that the operating-system account does not already protect, but a local HTTP API has its own exposure: any web page open in the same browser can send requests to `localhost`.

## Decision
No user accounts. Instead: bind the API to `127.0.0.1` only; a strict CORS allow-list naming the client origin; reject requests whose `Host` header is not a loopback name (against DNS rebinding); require `Content-Type: application/json` on state-changing JSON endpoints (simple cross-site form posts cannot send it); and, for the desktop build, a per-install token issued to the shell. Data is owned by the OS user.

## Consequences
- No identity, sessions or password storage to build or secure yet.
- The data model has no `owner_id`, so hosting would need a migration plus identity, authorization and per-tenant data isolation.

## Alternatives considered
**A local password:** friction with little protection. **Full authentication now:** speculative work for a hosted mode that is not planned.

## Revisit when
A second user, a hosted edition, or remote access (for example from a phone) enters scope.
