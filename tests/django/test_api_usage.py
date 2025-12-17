import pytest
from rest_framework.test import APIClient

from apps.users.models import User
from apps.billing.models import UserCreditWallet
from apps.api.models import APIKey


@pytest.mark.django_db
def test_api_usage_deducts_credit(monkeypatch):
    user = User.objects.create_user(username="apiuser", email="api@example.com", password="pass")
    # Wallet is auto-created via signal, so use get_or_create
    wallet, _ = UserCreditWallet.objects.get_or_create(user=user, defaults={"current_credits": 5})
    if wallet.current_credits != 5:
        wallet.current_credits = 5
        wallet.save()
    api_key = APIKey.objects.create_for_user(user)

    class DummyResponse:
        status_code = 200

        def json(self):
            return {"final_status": "valid"}

        def raise_for_status(self):
            return

    monkeypatch.setattr("apps.api.views.requests.post", lambda *args, **kwargs: DummyResponse())

    client = APIClient()
    client.force_authenticate(user=user)
    response = client.post(
        "/api/validate/",
        {"email": "foo@example.com", "ip_address": "1.1.1.1", "async_mode": False},
        HTTP_X_API_KEY=f"{api_key.prefix}.{api_key.plaintext}",
    )
    wallet.refresh_from_db()
    assert response.status_code == 200
    assert wallet.current_credits == 4


