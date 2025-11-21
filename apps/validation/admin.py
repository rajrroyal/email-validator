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


@admin.register(EmailValidationResult)
class EmailValidationResultAdmin(admin.ModelAdmin):
    list_display = ("request", "final_status", "deliverability_score")


admin.site.register(UsageLog)
admin.site.register(DisposableDomain)
admin.site.register(DomainReputation)
admin.site.register(CatchAllTestResult)


