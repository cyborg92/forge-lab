import httpx2
import pytest

from app.providers.model_provider import ProviderMessage
from app.providers.ollama.client import ChatServiceError, ChatTimeoutError, OllamaChatClient

MESSAGES = [ProviderMessage(role="user", content="hello")]


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


def make_client(handler: httpx2.MockTransport) -> OllamaChatClient:
    http = httpx2.AsyncClient(transport=handler, base_url="http://ollama.test")
    return OllamaChatClient(http, model="test-model")


@pytest.mark.anyio
async def test_generate_returns_content_and_token_counts() -> None:
    seen: dict = {}

    def handler(request: httpx2.Request) -> httpx2.Response:
        seen["body"] = request.content
        return httpx2.Response(
            200,
            json={"message": {"content": "hi"}, "prompt_eval_count": 3, "eval_count": 5},
        )

    result = await make_client(httpx2.MockTransport(handler)).generate(MESSAGES)

    assert (result.content, result.prompt_tokens, result.completion_tokens) == ("hi", 3, 5)
    assert b'"stream":false' in seen["body"].replace(b" ", b"")


@pytest.mark.anyio
async def test_timeout_maps_to_chat_timeout_error() -> None:
    def handler(request: httpx2.Request) -> httpx2.Response:
        raise httpx2.ReadTimeout("slow", request=request)

    with pytest.raises(ChatTimeoutError):
        await make_client(httpx2.MockTransport(handler)).generate(MESSAGES)


@pytest.mark.anyio
async def test_http_error_status_maps_to_service_error() -> None:
    def handler(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(500, text="secret provider body")

    with pytest.raises(ChatServiceError) as info:
        await make_client(httpx2.MockTransport(handler)).generate(MESSAGES)
    assert "secret" not in str(info.value)


@pytest.mark.anyio
async def test_malformed_body_maps_to_service_error() -> None:
    def handler(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(200, json={"unexpected": True})

    with pytest.raises(ChatServiceError):
        await make_client(httpx2.MockTransport(handler)).generate(MESSAGES)
