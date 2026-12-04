# 0012. Hand-build the seams; use libraries for the rest

- Status: Accepted
- Date: 2026-12-04
- Implemented: Applies to all work

## Context
The parts that decide whether Forge Lab is correct, private and safe are its seams. Everything else is commodity code that a maintained library does better.

## Decision
Write in-repo: the streaming path and cancellation, the provider protocol and adapters, the privacy guard, the context policy, the document state machine, the RAG path and citation mapping, the evaluation harness, and (later) the tool trust boundary and approval flow.

Use libraries for: database access and migrations, PDF and DOCX extraction, file-type sniffing, token counting, retries and backoff, the job queue, the vector client, Markdown rendering and syntax highlighting, and UI primitives. Each new dependency is pinned, has an acceptable licence (no AGPL in the shipped app), and is noted in the relevant ADR.

No orchestration frameworks (LangChain, LlamaIndex, or similar) unless a later ADR justifies one against the hand-built seams.

## Consequences
- The guarantees are visible in code and directly testable.
- More code to own at the seams; less everywhere else.

## Revisit when
A seam becomes a maintenance burden with no product-specific behaviour left in it.
