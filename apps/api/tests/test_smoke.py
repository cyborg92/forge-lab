from fastapi import FastAPI
from fastapi.testclient import TestClient


def test_testclient_works_without_httpx() -> None:
    app = FastAPI()

    @app.get("/ping")
    def ping() -> dict[str, str]:
        return {"ok": "yes"}

    assert TestClient(app).get("/ping").json() == {"ok": "yes"}
