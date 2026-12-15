from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class CamelModel(BaseModel):
    """Wire model: camelCase JSON, snake_case in Python (API_CONVENTIONS)."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)


class ChatMessage(CamelModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=20_000)


class ChatRequest(CamelModel):
    model_config = ConfigDict(extra="forbid")

    messages: list[ChatMessage] = Field(min_length=1, max_length=100)


class Usage(CamelModel):
    input_tokens: int | None = None
    output_tokens: int | None = None
    duration_ms: float


class ChatResponse(CamelModel):
    """Non-streaming reply. The request ID travels in the X-Request-ID header."""

    content: str
    usage: Usage
