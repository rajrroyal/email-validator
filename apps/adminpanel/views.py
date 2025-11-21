from django.contrib.auth.decorators import user_passes_test
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from apps.billing.models import CreditPackage
from apps.validation.models import DisposableDomain

from .forms import CreditPackageForm, DisposableDomainForm


def staff_required(view_func):
    return user_passes_test(lambda u: u.is_staff)(view_func)


@staff_required
def credit_packages(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = CreditPackageForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("adminpanel:credit_packages")
    else:
        form = CreditPackageForm()
    packages = CreditPackage.objects.all()
    return render(request, "adminpanel/credit_packages.html", {"form": form, "packages": packages})


@staff_required
def delete_credit_package(request: HttpRequest, pk: int) -> HttpResponse:
    package = get_object_or_404(CreditPackage, pk=pk)
    package.delete()
    return redirect("adminpanel:credit_packages")


@staff_required
def disposable_domains(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = DisposableDomainForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("adminpanel:disposable_domains")
    else:
        form = DisposableDomainForm()
    domains = DisposableDomain.objects.all()
    return render(request, "adminpanel/disposable_domains.html", {"form": form, "domains": domains})


@staff_required
def delete_disposable_domain(request: HttpRequest, pk: int) -> HttpResponse:
    domain = get_object_or_404(DisposableDomain, pk=pk)
    domain.delete()
    return redirect("adminpanel:disposable_domains")


