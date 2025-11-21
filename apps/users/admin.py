from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "email", "company_name", "is_email_verified", "api_rate_limit")
    search_fields = ("email", "company_name")
    list_filter = ("is_email_verified",)


