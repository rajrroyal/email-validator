import pytest
from fastapi.testclient import TestClient

from fastapi_service.main import app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("API_SHARED_SECRET", "test-secret")
    return TestClient(app)


def test_validate_email_success(client, monkeypatch):
    headers = {"X-API-Secret": "test-secret"}
    response = client.post(
        "/validate-email",
        json={"email": "hello@example.com", "ip": "1.1.1.1"},
        headers=headers,
    )
    assert response.status_code == 200
    data = response.json()
    assert "syntax_valid" in data


