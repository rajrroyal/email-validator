from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render

from apps.api.models import APIKey
from apps.billing.models import CreditPackage, UserCreditWallet
from apps.validation.models import EmailValidationRequest


@login_required
def home(request: HttpRequest) -> HttpResponse:
    wallet, _ = UserCreditWallet.objects.get_or_create(user=request.user)
    recent_validations = (
        EmailValidationRequest.objects.filter(user=request.user)
        .select_related("result")
        .order_by("-requested_at")[:10]
    )
    return render(
        request,
        "dashboard/home.html",
        {"wallet": wallet, "recent_validations": recent_validations},
    )


@login_required
def buy_credits(request: HttpRequest) -> HttpResponse:
    packages = CreditPackage.objects.filter(is_active=True).order_by("price_cents")
    return render(request, "dashboard/buy_credits.html", {"packages": packages})


@login_required
def purchase_success(request: HttpRequest) -> HttpResponse:
    messages.success(request, "Payment received. Credits will appear shortly.")
    return render(request, "dashboard/purchase_success.html")


@login_required
def api_keys(request: HttpRequest) -> HttpResponse:
    keys = APIKey.objects.filter(user=request.user)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "create":
            key = APIKey.objects.create_for_user(request.user)
            messages.success(request, f"New API key: {key.prefix}.{key.plaintext}")
        elif action == "revoke":
            key_id = request.POST.get("key_id")
            APIKey.objects.filter(id=key_id, user=request.user).update(is_active=False)
        return redirect("dashboard:api_keys")
    return render(request, "dashboard/api_keys.html", {"keys": keys})


@login_required
def validation_history(request: HttpRequest) -> HttpResponse:
    items = (
        EmailValidationRequest.objects.filter(user=request.user)
        .select_related("result")
        .order_by("-requested_at")[:50]
    )
    return render(request, "dashboard/validation_history.html", {"items": items})


@login_required
def profile(request: HttpRequest) -> HttpResponse:
    password_form = PasswordChangeForm(user=request.user, data=request.POST or None)
    if request.method == "POST" and password_form.is_valid():
        password_form.save()
        messages.success(request, "Password updated.")
        return redirect("dashboard:profile")
    return render(request, "dashboard/profile.html", {"password_form": password_form})


@login_required
def logout_view(request: HttpRequest) -> HttpResponse:
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


