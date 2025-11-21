from celery import Celery
import os


celery_app = Celery("fastapi_engine")
celery_app.conf.broker_url = os.getenv("REDIS_URL", "redis://redis:6379/0")


def enqueue_validation(user_id: int, email: str, ip: str):
    return celery_app.send_task("apps.validation.tasks.async_validate_email", args=[user_id, email, ip])


