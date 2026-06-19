from django.contrib import admin

from .models import (
    CatchAllTestResult,
    DisposableDomain,
    DomainReputation,
    EmailValidationRequest,
    EmailValidationResult,
    UsageLog,
)


@admin.register(EmailValidationRequest)
class EmailValidationRequestAdmin(admin.ModelAdmin):
    list_display = ("email", "user", "status", "requested_at")
    search_fields = ("email",)
    list_per_page = 50


@admin.register(EmailValidationResult)
class EmailValidationResultAdmin(admin.ModelAdmin):
    list_display = ("email", "final_status", "deliverability_score", "created_at")
    search_fields = ("request__email", "final_status")
    list_per_page = 50

    @admin.display(description="Email", ordering="request__email")
    def email(self, obj: EmailValidationResult) -> str:
        return obj.request.email


@admin.register(DisposableDomain)
class DisposableDomainAdmin(admin.ModelAdmin):
    list_display = ("domain", "source", "updated_at")
    search_fields = ("domain", "source")
    ordering = ("domain",)
    list_per_page = 50


@admin.register(DomainReputation)
class DomainReputationAdmin(admin.ModelAdmin):
    list_display = ("domain", "score", "bounce_rate", "last_checked")
    search_fields = ("domain",)
    ordering = ("domain",)
    list_per_page = 50


@admin.register(CatchAllTestResult)
class CatchAllTestResultAdmin(admin.ModelAdmin):
    list_display = ("domain", "is_catch_all", "checked_at")
    search_fields = ("domain",)
    ordering = ("domain",)
    list_per_page = 50


@admin.register(UsageLog)
class UsageLogAdmin(admin.ModelAdmin):
    list_display = ("email", "user", "status", "credits_used", "created_at")
    search_fields = ("email", "status")
    list_per_page = 50

