from django.urls import path

from .views import EmailValidationView

app_name = "api"

urlpatterns = [
    path("validate/", EmailValidationView.as_view(), name="validate_email"),
]


