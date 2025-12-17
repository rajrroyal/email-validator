import pytest
from fastapi.testclient import TestClient
from fastapi import HTTPException, status

from fastapi_service.main import app
from fastapi_service import deps


@pytest.fixture
def client(monkeypatch):
    # Patch both the constant and create a new function that uses it
    monkeypatch.setattr(deps, "API_SHARED_SECRET", "test-secret")
    
    # Also need to patch the function to ensure it uses the new value
    original_func = deps.authenticate_key
    
    def patched_authenticate_key(x_api_secret: str | None = None):
        from fastapi import Header
        if x_api_secret == deps.API_SHARED_SECRET:
            return True
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid shared secret")
    
    monkeypatch.setattr(deps, "authenticate_key", patched_authenticate_key)
    # Also patch in main module
    import fastapi_service.main
    monkeypatch.setattr(fastapi_service.main, "authenticate_key", patched_authenticate_key)
    
    return TestClient(app)


@pytest.mark.django_db
def test_validate_email_success(client):
    headers = {"X-API-Secret": "test-secret"}
    response = client.post(
        "/validate-email",
        json={"email": "hello@example.com", "ip": "1.1.1.1"},
        headers=headers,
    )
    assert response.status_code == 200, f"Expected 200, got {response.status_code}: {response.text}"
    data = response.json()
    assert "syntax_valid" in data


