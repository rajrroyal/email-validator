import hashlib
import os

from django.conf import settings
from django.db import models
from django.utils import timezone


class APIKeyManager(models.Manager):
    def create_for_user(self, user):
        raw_key = os.urandom(24).hex()
        prefix = raw_key[:8]
        key_hash = hashlib.sha256(raw_key.encode()).hexdigest()
        instance = self.create(user=user, key_hash=key_hash, prefix=prefix)
        instance.plaintext = raw_key
        return instance


class APIKey(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="api_keys")
    key_hash = models.CharField(max_length=128, unique=True)
    prefix = models.CharField(max_length=12, unique=True)
    is_active = models.BooleanField(default=True)
    last_used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = APIKeyManager()

    def mark_used(self):
        self.last_used_at = timezone.now()
        self.save(update_fields=["last_used_at"])

    def verify(self, plaintext: str) -> bool:
        candidate = hashlib.sha256(plaintext.encode()).hexdigest()
        return candidate == self.key_hash

    def __str__(self) -> str:
        return f"{self.user.email} ({self.prefix})"


