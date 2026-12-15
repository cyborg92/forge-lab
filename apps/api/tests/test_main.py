from uuid import UUID, uuid4

from fastapi.testclient import TestClient

from app.main import create_app


def get_with(headers: dict[str, str] | None = None):
    # The context manager runs the lifespan (startup and shutdown).
    with TestClient(create_app()) as client:
        return client.get("/does-not-exist", headers=headers)


def test_generates_a_request_id_when_none_is_sent() -> None:
    response = get_with()

    assert response.status_code == 404
    UUID(response.headers["X-Request-ID"])


def test_reuses_a_valid_client_request_id() -> None:
    sent = str(uuid4())

    assert get_with({"X-Request-ID": sent}).headers["X-Request-ID"] == sent


def test_replaces_an_invalid_client_request_id() -> None:
    received = get_with({"X-Request-ID": "not-a-uuid\r\nx"}).headers["X-Request-ID"]

    UUID(received)


def test_lifespan_creates_and_closes_the_shared_client() -> None:
    app = create_app()
    with TestClient(app):
        client = app.state.http_client
        assert str(client.base_url).startswith("http://127.0.0.1:11434")
        assert not client.is_closed
    assert client.is_closed
