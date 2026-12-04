# Architecture Decision Records

Each record states the context, the decision, its consequences, and when to revisit it. Status is **Accepted** (decided), **Proposed** (under discussion), or **Superseded by NNNN**. A record says separately whether the decision is implemented yet.

| # | Decision | Status | Implemented |
|---|---|---|---|
| [0001](0001-modular-monolith.md) | Modular monolith | Accepted | Not yet (no backend) |
| [0002](0002-monorepo-plain-folders.md) | One repository with plain folders; no Nx or Turborepo | Accepted | Partly (`apps/web`, Makefile and CI paths done; `apps/api` pending) |
| [0003](0003-angular-csr.md) | Angular with client-side rendering | Accepted | Yes |
| [0004](0004-no-micro-frontends.md) | No micro-frontends; lazy feature boundaries | Accepted | Partly (structure in place, no features yet) |
| [0005](0005-fastapi-backend.md) | Python and FastAPI backend; pinned requirements now, uv lockfile before release | Accepted | Partly (skeleton and `requirements.txt`) |
| [0006](0006-postgresql-pgvector.md) | PostgreSQL with pgvector | Accepted | Not yet |
| [0007](0007-sse-streaming.md) | Server-Sent Events over POST, read with `fetch` | Accepted | Not yet |
| [0008](0008-provider-abstraction.md) | Provider protocol and normalized events; Ollama first | Accepted | Not yet |
| [0009](0009-local-model-runtime.md) | Detect a user-installed Ollama first; bundle later | Accepted | Not yet |
| [0010](0010-local-single-user.md) | Local, single user, no login; harden localhost | Accepted | Not yet |
| [0011](0011-background-processing.md) | In-process jobs first, then Redis and a worker | Accepted | Not yet |
| [0012](0012-build-versus-library.md) | Hand-build the seams; use libraries for the rest | Accepted | Applies to all work |
| [0013](0013-privacy-invariant.md) | Privacy invariant enforced in code | Accepted | Partly (fonts self-hosted; no-egress test pending) |
| [0014](0014-deployment-targets-and-packaging.md) | Web first, with portable seams for desktop and mobile | Proposed | Not yet |

Template for new records:

```markdown
# NNNN. Title

- Status: Proposed | Accepted | Superseded by NNNN
- Date: YYYY-MM-DD
- Implemented: Yes | Partly | Not yet

## Context
## Decision
## Consequences
## Alternatives considered
## Revisit when
```
