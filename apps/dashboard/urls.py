from django.urls import path

from . import views

app_name = "dashboard"

urlpatterns = [
    path("", views.home, name="home"),
    path("buy/", views.buy_credits, name="buy_credits"),
    path("purchase-success/", views.purchase_success, name="purchase_success"),
    path("api-keys/", views.api_keys, name="api_keys"),
    path("history/", views.validation_history, name="validation_history"),
    path("profile/", views.profile, name="profile"),
    path("logout/", views.logout_view, name="logout"),
]


