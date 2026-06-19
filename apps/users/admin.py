from django.contrib import admin

from .models import ContactSubmission, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "company_name", "is_email_verified", "api_rate_limit")
    search_fields = ("email", "company_name")
    list_filter = ("is_email_verified",)


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "ip_address", "created_at")
    list_per_page = 50

