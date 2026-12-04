# 0008. Provider protocol and normalized events; Ollama first

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Model choice is a core product promise: local models first, then external providers. Each provider has its own request shape, streaming format, error codes and capabilities. If the client or the chat service knew those differences, every new provider would ripple through the system.

## Decision
A backend `ModelProvider` protocol:

```python
class ModelProvider(Protocol):
    async def list_models(self) -> list[ModelInfo]: ...
    def stream_chat(self, request: ChatRequest) -> AsyncIterator[ChatEvent]: ...
    async def health_check(self) -> ProviderHealth: ...
```

Adapters translate to and from a small set of normalized events: `response.started`, `content.delta`, `citation.added`, `usage.completed`, `response.completed`, `response.failed`. Errors map to a shared error-code catalogue. The first adapter is Ollama. The second is an OpenAI-compatible adapter, which reaches many local and hosted servers through one implementation. A provider-specific adapter is added only when a needed capability is unreachable through the compatible API.

## Consequences
- The web client and the chat service are provider-neutral; adding a provider is a backend adapter plus configuration.
- Tests use a fake provider that emits scripted events, including failures, with no network.
- The event contract is a lowest common denominator; provider-specific features (tool calls, reasoning traces, images) need an explicit extension to the contract.
- `ModelInfo` carries capabilities (context window, vision, tools), so the context policy and the UI can adapt.

## Alternatives considered
**Calling providers from the client:** leaks keys and endpoints into the browser, bypasses the privacy guard, and breaks CORS. **A third-party gateway library:** saves adapter code but hides the seam that defines this product's guarantees.

## Revisit when
More than two adapters exist, or a capability (tool calling, image input) needs to cross the seam.
