from django.contrib import admin

from .models import CreditPackage, UserCreditWallet, CreditTransaction, PaymentOrder


@admin.register(CreditPackage)
class CreditPackageAdmin(admin.ModelAdmin):
    list_display = ("name", "credits_amount", "price_cents", "is_active")
    list_filter = ("is_active",)


@admin.register(UserCreditWallet)
class UserCreditWalletAdmin(admin.ModelAdmin):
    list_display = ("user", "current_credits", "total_purchased", "updated_at")
    search_fields = ("user__email",)


@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    list_display = ("wallet", "tx_type", "amount", "balance_after", "reason", "created_at")
    list_filter = ("tx_type",)


@admin.register(PaymentOrder)
class PaymentOrderAdmin(admin.ModelAdmin):
    list_display = ("user", "package", "provider", "status", "created_at")
    list_filter = ("provider", "status")


