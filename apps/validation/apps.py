from django.apps import AppConfig


class ValidationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.validation"

    def ready(self) -> None:
        from . import admin  # noqa: F401


