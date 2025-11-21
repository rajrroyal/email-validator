from django.conf import settings
from django.db import models, transaction


class CreditPackage(models.Model):
    name = models.CharField(max_length=64)
    credits_amount = models.PositiveIntegerField()
    price_cents = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.credits_amount} credits)"

    @property
    def price_display(self) -> str:
        return f"{self.price_cents / 100:.2f}"


class UserCreditWallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    current_credits = models.PositiveIntegerField(default=0)
    total_purchased = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Wallet<{self.user_id}>"

    def apply_credit(self, amount: int, reason: str, meta: dict | None = None) -> "CreditTransaction":
        with transaction.atomic():
            self.refresh_from_db()
            self.current_credits = models.F("current_credits") + amount
            update_fields = ["current_credits", "updated_at"]
            if amount > 0:
                self.total_purchased = models.F("total_purchased") + amount
                update_fields.append("total_purchased")
            self.save(update_fields=update_fields)
            self.refresh_from_db()
            return CreditTransaction.objects.create(
                wallet=self,
                tx_type=CreditTransaction.CREDIT if amount >= 0 else CreditTransaction.DEBIT,
                amount=abs(amount),
                balance_after=self.current_credits,
                reason=reason,
                meta=meta or {},
            )


class CreditTransaction(models.Model):
    CREDIT = "credit"
    DEBIT = "debit"
    TX_TYPES = ((CREDIT, "Credit"), (DEBIT, "Debit"))

    wallet = models.ForeignKey(UserCreditWallet, on_delete=models.CASCADE, related_name="transactions")
    tx_type = models.CharField(max_length=6, choices=TX_TYPES)
    amount = models.PositiveIntegerField()
    balance_after = models.PositiveIntegerField()
    reason = models.CharField(max_length=255)
    meta = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)


class PaymentOrder(models.Model):
    PROVIDERS = (("stripe", "Stripe"), ("razorpay", "Razorpay"))

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    package = models.ForeignKey(CreditPackage, on_delete=models.PROTECT)
    provider = models.CharField(max_length=16, choices=PROVIDERS)
    provider_reference = models.CharField(max_length=255, unique=True)
    status = models.CharField(max_length=32, default="pending")
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    fulfilled_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ("-created_at",)


