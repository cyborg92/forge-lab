from collections.abc import AsyncIterator, Sequence

from app.providers.model_provider import ChatEvent, ProviderMessage


class FakeProvider:
    """Scripted ModelProvider for tests: emits the given events, no network.

    If `fail_with` is set, the error is raised after all events were emitted,
    which simulates a stream that breaks midway.
    """

    def __init__(self, events: Sequence[ChatEvent], fail_with: Exception | None = None) -> None:
        self._events = list(events)
        self._fail_with = fail_with
        self.calls: list[tuple[Sequence[ProviderMessage], str]] = []

    def stream_chat(
        self, messages: Sequence[ProviderMessage], model: str
    ) -> AsyncIterator[ChatEvent]:
        self.calls.append((messages, model))
        return self._stream()

    async def _stream(self) -> AsyncIterator[ChatEvent]:
        for event in self._events:
            yield event
        if self._fail_with is not None:
            raise self._fail_with
