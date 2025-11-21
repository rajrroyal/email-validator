from celery import shared_task
from django.utils import timezone

from .models import CatchAllTestResult, DomainReputation, EmailValidationRequest, UsageLog


@shared_task(bind=True)
def async_validate_email(self, request_id: int) -> None:
    request = EmailValidationRequest.objects.get(id=request_id)
    # Placeholder: integrate with FastAPI engine
    request.status = "completed"
    request.completed_at = timezone.now()
    request.save(update_fields=["status", "completed_at"])


@shared_task
def update_domain_reputation(domain: str) -> None:
    DomainReputation.objects.update_or_create(domain=domain, defaults={"score": 80})


@shared_task
def catch_all_detector(domain: str) -> None:
    CatchAllTestResult.objects.update_or_create(domain=domain, defaults={"is_catch_all": False})


@shared_task
def process_bulk_csv(path: str) -> None:
    # stub for CSV processing
    return path


@shared_task
def cleanup_stale_logs() -> None:
    UsageLog.objects.filter(created_at__lt=timezone.now() - timezone.timedelta(days=30)).delete()


