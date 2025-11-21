from django.urls import path

from . import views

app_name = "billing"

urlpatterns = [
    path("buy/<int:package_id>/checkout/", views.create_checkout_session, name="checkout"),
    path("webhooks/stripe/", views.stripe_webhook, name="stripe_webhook"),
]


