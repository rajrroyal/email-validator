from django.contrib import admin

from .models import APIKey


@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ("prefix", "user", "is_active", "last_used_at", "created_at")
    search_fields = ("prefix", "user__email")
    list_filter = ("is_active", "created_at")

