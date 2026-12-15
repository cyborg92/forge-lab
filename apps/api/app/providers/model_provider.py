from collections.abc import AsyncIterator, Sequence
from dataclasses import dataclass
from typing import Literal, Protocol


@dataclass(frozen=True)
class ContentDelta:
    """Represent a chunk of content from a model response."""

    text: str
    type: Literal["content.delta"] = "content.delta"


@dataclass(frozen=True)
class ResponseCompleted:
    """Represent a completed model response."""

    finish_reason: Literal["stop", "length", "cancelled"]
    type: Literal["response.completed"] = "response.completed"


@dataclass(frozen=True)
class UsageCompleted:
    """Represent usage information for a model response."""

    input_tokens: int | None
    output_tokens: int | None
    type: Literal["usage.completed"] = "usage.completed"


@dataclass(frozen=True)
class ProviderMessage:
    """A message in the conversation sent to a provider."""

    role: str
    content: str


ChatEvent = ContentDelta | ResponseCompleted | UsageCompleted


class ModelProvider(Protocol):
    """One adapter per model backend; yields normalized events."""

    def stream_chat(
        self, messages: Sequence[ProviderMessage], model: str
    ) -> AsyncIterator[ChatEvent]:
        """Stream chat responses from the model."""
        ...
