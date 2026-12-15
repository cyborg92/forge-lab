from uuid import UUID

from fastapi.testclient import TestClient

from app.main import create_app


def test_health_returns_ok_with_a_request_id() -> None:
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    UUID(response.headers["X-Request-ID"])


def test_health_is_not_served_outside_the_versioned_prefix() -> None:
    with TestClient(create_app()) as client:
        assert client.get("/health").status_code == 404


def test_health_rejects_other_methods() -> None:
    with TestClient(create_app()) as client:
        assert client.post("/api/v1/health").status_code == 405
