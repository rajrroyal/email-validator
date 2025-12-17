import json

import pytest
import stripe
from django.urls import reverse

from apps.billing.models import CreditPackage, PaymentOrder, UserCreditWallet
from apps.users.models import User


@pytest.mark.django_db
def test_stripe_webhook_credit_wallet(client, settings, monkeypatch):
    user = User.objects.create_user(username="tester", email="tester@example.com", password="pass")
    package = CreditPackage.objects.create(name="Pack", credits_amount=100, price_cents=1000)
    # Wallet is auto-created via signal, so just get it
    wallet = UserCreditWallet.objects.get(user=user)

    PaymentOrder.objects.create(
        user=user,
        package=package,
        provider="stripe",
        provider_reference="sess_123",
    )

    class MockEvent:
        def __getitem__(self, item):
            return getattr(self, item)

    def construct_event(payload, sig, secret):
        event = {
            "id": "evt_123",
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "sess_123",
                    "metadata": {"user_id": user.id, "package_id": package.id},
                }
            },
        }
        return event

    monkeypatch.setattr("stripe.Webhook.construct_event", construct_event)

    payload = json.dumps({"dummy": True})
    response = client.post(
        reverse("billing:stripe_webhook"),
        data=payload,
        content_type="application/json",
    )
    wallet.refresh_from_db()
    assert response.status_code == 200
    assert wallet.current_credits == package.credits_amount


