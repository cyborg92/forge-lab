from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: Literal["ok"]


@router.get("/health", summary="API liveness")
async def get_health() -> HealthResponse:
    """Report that the API process is up. It does not check Ollama or other dependencies."""
    return HealthResponse(status="ok")
