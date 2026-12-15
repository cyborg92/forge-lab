from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import httpx2
from fastapi import FastAPI

from app.config import get_settings
from app.health.router import router as health_router
from app.shared.request_id import RequestIdMiddleware

API_PREFIX = "/api/v1"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    settings = get_settings()
    # One shared client for the whole app. A short connect timeout fails fast when
    # Ollama is down; the read timeout is longer because a cold model loads slowly.
    async with httpx2.AsyncClient(
        base_url=settings.ollama_base_url,
        timeout=httpx2.Timeout(settings.ollama_timeout_seconds, connect=5.0),
    ) as http_client:
        app.state.http_client = http_client
        yield


def create_app() -> FastAPI:
    fastapi_app = FastAPI(title="Forge Lab API", version="0.0.0", lifespan=lifespan)
    fastapi_app.add_middleware(RequestIdMiddleware)
    fastapi_app.include_router(health_router, prefix=API_PREFIX)
    return fastapi_app


app = create_app()
