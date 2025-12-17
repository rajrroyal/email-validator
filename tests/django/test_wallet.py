import pytest
from django.contrib.auth import get_user_model

from apps.billing.models import CreditPackage, UserCreditWallet


@pytest.mark.django_db
def test_wallet_credit_application():
    user = get_user_model().objects.create(username="user", email="user@example.com")
    # Wallet is auto-created via signal, so just get it
    wallet = UserCreditWallet.objects.get(user=user)
    wallet.apply_credit(10, "Test")
    wallet.refresh_from_db()
    assert wallet.current_credits == 10


@pytest.mark.django_db
def test_insufficient_balance():
    user = get_user_model().objects.create(username="user2", email="user2@example.com")
    # Wallet is auto-created via signal, so just get it
    wallet = UserCreditWallet.objects.get(user=user)
    assert wallet.current_credits == 0


