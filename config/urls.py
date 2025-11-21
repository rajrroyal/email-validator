from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls")),
    path("api/", include("apps.api.urls")),
    path("billing/", include("apps.billing.urls")),
    path("adminpanel/", include("apps.adminpanel.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
]


