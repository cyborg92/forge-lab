import pytest

from app.providers.model_provider import (
    ChatEvent,
    ContentDelta,
    ModelProvider,
    ProviderMessage,
    ResponseCompleted,
)
from tests.fakes import FakeProvider

MESSAGES = [ProviderMessage(role="user", content="hi")]


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


async def collect(provider: ModelProvider) -> list[ChatEvent]:
    return [event async for event in provider.stream_chat(MESSAGES, "test-model")]


@pytest.mark.anyio
async def test_events_arrive_in_order_ending_with_one_terminal_event() -> None:
    script = [
        ContentDelta(text="Hel"),
        ContentDelta(text="lo"),
        ResponseCompleted(finish_reason="stop"),
    ]

    events = await collect(FakeProvider(script))

    assert events == script
    assert [e.type for e in events] == ["content.delta", "content.delta", "response.completed"]


@pytest.mark.anyio
async def test_provider_receives_messages_and_model() -> None:
    provider = FakeProvider([ResponseCompleted(finish_reason="stop")])

    await collect(provider)

    assert provider.calls == [(MESSAGES, "test-model")]


@pytest.mark.anyio
async def test_midstream_failure_keeps_earlier_events_then_raises() -> None:
    provider = FakeProvider([ContentDelta(text="par")], fail_with=RuntimeError("boom"))
    received: list[ChatEvent] = []

    with pytest.raises(RuntimeError, match="boom"):
        async for event in provider.stream_chat(MESSAGES, "test-model"):
            received.append(event)

    assert received == [ContentDelta(text="par")]


def test_events_are_immutable() -> None:
    delta = ContentDelta(text="x")
    with pytest.raises(AttributeError):
        delta.text = "y"  # type: ignore[misc]


def test_event_type_discriminators_match_the_wire_names() -> None:
    assert ContentDelta(text="x").type == "content.delta"
    assert ResponseCompleted(finish_reason="length").type == "response.completed"
