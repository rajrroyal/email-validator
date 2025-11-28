from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm, UserCreationForm
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.http import require_http_methods
import requests
import json

from django.conf import settings

from apps.api.models import APIKey
from apps.validation.models import EmailValidationRequest


DAILY_LIMIT = 10


def _client_ip(request: HttpRequest) -> str:
    return request.META.get("REMOTE_ADDR", "0.0.0.0")


def home(request: HttpRequest) -> HttpResponse:
    ip = _client_ip(request)
    today = timezone.now().date()
    base_qs = EmailValidationRequest.objects.filter(requested_at__date=today)
    if request.user.is_authenticated:
        used = base_qs.filter(user=request.user).count()
    else:
        used = base_qs.filter(ip_address=ip).count()
    remaining = max(DAILY_LIMIT - used, 0)

    return render(
        request,
        "dashboard/home.html",
        {
            "remaining": remaining,
        },
    )


@login_required
def buy_credits(request: HttpRequest) -> HttpResponse:
    # Temporarily disabled paid plans; keep page but show message.
    messages.info(request, "Paid credit packages are currently disabled. Enjoy 10 free validations per day.")
    return render(request, "dashboard/buy_credits.html", {"packages": []})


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


def signup(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect("dashboard:home")
    
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect("dashboard:home")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
@require_http_methods(["POST"])
def validate_email_ajax(request: HttpRequest) -> JsonResponse:
    """AJAX endpoint for email validation (public, no CSRF required for React)."""
    ip = _client_ip(request)
    today = timezone.now().date()
    base_qs = EmailValidationRequest.objects.filter(requested_at__date=today)
    
    if request.user.is_authenticated:
        used = base_qs.filter(user=request.user).count()
    else:
        used = base_qs.filter(ip_address=ip).count()
    remaining = max(DAILY_LIMIT - used, 0)
    
    if remaining <= 0:
        return JsonResponse({
            "error": "Daily limit reached. Please come back tomorrow.",
            "remaining": 0
        }, status=429)
    
    try:
        data = json.loads(request.body)
        email = data.get("email", "").strip()
    except (json.JSONDecodeError, KeyError):
        return JsonResponse({"error": "Invalid request. Please provide 'email' in JSON body."}, status=400)
    
    if not email:
        return JsonResponse({"error": "Please enter an email address."}, status=400)
    
    req = EmailValidationRequest.objects.create(
        user=request.user if request.user.is_authenticated else None,
        email=email,
        source="dashboard",
        ip_address=ip,
    )
    
    try:
        resp = requests.post(
            f"{settings.FASTAPI_URL}/validate-email",
            json={"email": email, "ip": ip, "request_id": req.id},
            headers={"X-API-Secret": settings.API_SHARED_SECRET},
            timeout=30,
        )
        resp.raise_for_status()
        result = resp.json()
        req.status = "completed"
        req.save(update_fields=["status"])
        
        # Recompute remaining
        used += 1
        remaining = max(DAILY_LIMIT - used, 0)
        
        return JsonResponse({
            "success": True,
            "result": result,
            "remaining": remaining
        })
    except requests.Timeout:
        return JsonResponse({
            "error": "Validation service timeout. Please try again.",
            "remaining": remaining
        }, status=504)
    except requests.RequestException as exc:
        return JsonResponse({
            "error": f"Validation service unavailable: {str(exc)}",
            "remaining": remaining
        }, status=503)


