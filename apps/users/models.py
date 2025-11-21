from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    is_email_verified = models.BooleanField(default=False)
    company_name = models.CharField(max_length=255, blank=True)
    api_rate_limit = models.PositiveIntegerField(default=1000)

    def __str__(self) -> str:
        return self.email or self.username


