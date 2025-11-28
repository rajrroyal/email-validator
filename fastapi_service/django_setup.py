"""
Initialize Django for use in FastAPI service.
This allows FastAPI to access Django models for business logic.
"""
import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

# Now we can import Django models
from apps.validation.models import EmailValidationRequest, DisposableDomain
from django.utils import timezone
from django.db.models import Q

DAILY_LIMIT = 10


def is_disposable_domain(domain: str) -> bool:
    """Check if domain is in disposable domains list."""
    return DisposableDomain.objects.filter(domain=domain.lower()).exists()


def check_daily_limit(user_id: int | None, ip_address: str) -> tuple[int, int]:
    """
    Check daily validation limit for user or IP.
    Returns (used, remaining).
    """
    today = timezone.now().date()
    base_qs = EmailValidationRequest.objects.filter(requested_at__date=today)
    
    if user_id:
        used = base_qs.filter(user_id=user_id).count()
    else:
        used = base_qs.filter(ip_address=ip_address).count()
    
    remaining = max(DAILY_LIMIT - used, 0)
    return used, remaining


def create_validation_request(
    email: str,
    ip_address: str,
    user_id: int | None = None,
    source: str = "api",
) -> EmailValidationRequest:
    """Create a validation request record."""
    return EmailValidationRequest.objects.create(
        user_id=user_id,
        email=email,
        source=source,
        ip_address=ip_address,
    )


def update_validation_request_status(request_id: int, status: str):
    """Update validation request status."""
    EmailValidationRequest.objects.filter(id=request_id).update(
        status=status,
        completed_at=timezone.now(),
    )

