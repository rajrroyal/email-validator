from django.urls import path

from . import views

app_name = "adminpanel"

urlpatterns = [
    path("credit-packages/", views.credit_packages, name="credit_packages"),
    path("credit-packages/<int:pk>/delete/", views.delete_credit_package, name="credit_package_delete"),
    path("disposable-domains/", views.disposable_domains, name="disposable_domains"),
    path("disposable-domains/<int:pk>/delete/", views.delete_disposable_domain, name="disposable_domain_delete"),
    path("domain-reputation/", views.domain_reputation, name="domain_reputation"),
    path("domain-reputation/<int:pk>/delete/", views.delete_domain_reputation, name="domain_reputation_delete"),
]
