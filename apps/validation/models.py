from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.db import models

from apps.api.models import APIKey


class EmailValidationRequest(models.Model):
    SOURCE_CHOICES = (
        ("dashboard", "Dashboard"),
        ("api", "API"),
        ("bulk", "Bulk"),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE)
    email = models.EmailField()
    source = models.CharField(max_length=32, choices=SOURCE_CHOICES)
    ip_address = models.GenericIPAddressField()
    status = models.CharField(max_length=16, default="pending")
    requested_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self) -> str:
        return f"{self.email} ({self.status})"


class EmailValidationResult(models.Model):
    request = models.OneToOneField(EmailValidationRequest, on_delete=models.CASCADE, related_name="result")
    syntax_valid = models.BooleanField()
    mx_records = ArrayField(models.CharField(max_length=255), default=list)
    smtp_connect = models.BooleanField()
    inbox_exists = models.BooleanField()
    catch_all_detected = models.BooleanField()
    disposable = models.BooleanField()
    domain_age_days = models.IntegerField()
    smtp_logs = models.TextField()
    deliverability_score = models.IntegerField()
    final_status = models.CharField(max_length=16)
    raw_payload = models.JSONField(default=dict)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.request.email} ({self.final_status})"


class UsageLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    api_key = models.ForeignKey(APIKey, null=True, blank=True, on_delete=models.SET_NULL)
    email = models.EmailField()
    credits_used = models.PositiveIntegerField(default=1)
    ip_address = models.GenericIPAddressField()
    status = models.CharField(max_length=16)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.email} ({self.status})"


class DisposableDomain(models.Model):
    domain = models.CharField(max_length=255, unique=True)
    source = models.CharField(max_length=64)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.domain


class DomainReputation(models.Model):
    domain = models.CharField(max_length=255, unique=True)
    score = models.IntegerField()
    bounce_rate = models.FloatField(default=0.0)
    last_checked = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.domain


class CatchAllTestResult(models.Model):
    domain = models.CharField(max_length=255)
    is_catch_all = models.BooleanField()
    checked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.domain


