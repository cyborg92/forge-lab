# 0013. Privacy invariant enforced in code

- Status: Accepted
- Date: 2026-12-04
- Implemented: Partly. Fonts are self-hosted from npm packages (OFL-1.1) and the client makes no third-party requests. The backend rules and the no-egress test are not built yet.

## Context
"Privacy-first" is the product's main promise. It must be a checkable rule, not a tagline, and it must stay honest: once the user picks an external model, content does leave the machine.

## Decision
**Conversation and document content leave the device only to a model provider the user explicitly selected for that message.** Concretely:

1. Every provider has a locality (`on_device`, `local_network`, `external`), shown on every model and on every assistant message.
2. The chat service sends content only to the provider bound to the message. Secondary calls (titles, summaries) use the same provider; embeddings use a local model unless the user changes that setting explicitly.
3. The first time a conversation sends content to an `external` provider, the client asks for confirmation and states that the history goes too.
4. No telemetry, analytics, crash reporting, CDN scripts, remote fonts or remote images in the client or the API. Update checks, if added, send no content and can be turned off.
5. Logs do not contain message or document content.
6. A test asserts that with only local providers enabled, no outbound request goes to a non-loopback address.

## Consequences
- Some conveniences are excluded or must be opt-in: web search, cloud sync, shared links, hosted embeddings.
- The guarantee depends on the provider: an external provider's retention policy is outside Forge Lab's control, and the UI says so rather than implying otherwise.

## Revisit when
Never relaxed silently. Any feature that sends content off the device needs its own ADR, explicit opt-in, and a visible indicator.
