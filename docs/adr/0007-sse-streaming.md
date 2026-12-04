# 0007. Server-Sent Events over POST, read with fetch

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Answers must appear token by token and must be stoppable. The flow is request then one-way stream. The request body (messages, model, options) is too large and too sensitive for a query string.

## Decision
`POST /api/v1/chat/stream` returns `text/event-stream` with named events (see `API_CONVENTIONS.md`). The client reads it with `fetch` and a `ReadableStream`, wrapped in an `Observable`. Unsubscribing calls `AbortController.abort()`; the server treats the disconnect as cancellation and closes the upstream model stream.

## Consequences
- Plain HTTP: works through proxies, is easy to log, and needs no connection upgrade or extra protocol.
- `EventSource` cannot be used because it cannot POST, so the client parses SSE frames itself, and HttpClient interceptors do not apply to this one service.
- Errors after the first byte cannot use HTTP status codes and travel as `response.failed` events.
- Proxies that buffer must be avoided or disabled (`Cache-Control: no-cache`, `X-Accel-Buffering: no`, no compression on the stream).

## Alternatives considered
**WebSockets:** two-way, which is not needed yet, plus connection-state management and custom auth. **Long polling:** higher latency and more requests.

## Revisit when
The product needs true two-way interaction during generation, for example voice or collaborative sessions.
