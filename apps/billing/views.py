import stripe
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from .models import CreditPackage, PaymentOrder, UserCreditWallet


@login_required
def buy_credits(request: HttpRequest) -> HttpResponse:
    packages = CreditPackage.objects.filter(is_active=True).order_by("price_cents")
    return render(request, "dashboard/buy_credits.html", {"packages": packages})


@login_required
def create_checkout_session(request: HttpRequest, package_id: int) -> HttpResponse:
    package = get_object_or_404(CreditPackage, pk=package_id, is_active=True)
    stripe.api_key = settings.STRIPE_SECRET_KEY
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        mode="payment",
        line_items=[
            {
                "price_data": {
                    "currency": "usd",
                    "product_data": {"name": package.name},
                    "unit_amount": package.price_cents,
                },
                "quantity": 1,
            }
        ],
        metadata={"user_id": request.user.id, "package_id": package.id},
        success_url=request.build_absolute_uri(reverse("dashboard:purchase_success")),
        cancel_url=request.build_absolute_uri(reverse("dashboard:buy_credits")),
    )
    PaymentOrder.objects.create(
        user=request.user,
        package=package,
        provider="stripe",
        provider_reference=session.id,
        metadata={"checkout_url": session.url},
    )
    return redirect(session.url)


@csrf_exempt
def stripe_webhook(request: HttpRequest) -> HttpResponse:
    payload = request.body
    sig_header = request.META.get("HTTP_STRIPE_SIGNATURE", "")
    stripe.api_key = settings.STRIPE_SECRET_KEY

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, settings.STRIPE_WEBHOOK_SECRET)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({"error": "invalid signature"}, status=400)

    if event["type"] == "checkout.session.completed":
        data = event["data"]["object"]
        user_id = data["metadata"]["user_id"]
        package_id = data["metadata"]["package_id"]
        order = PaymentOrder.objects.filter(provider_reference=data["id"]).first()
        if order and order.status != "fulfilled":
            wallet, _ = UserCreditWallet.objects.get_or_create(user_id=user_id)
            wallet.apply_credit(int(order.package.credits_amount), "Stripe purchase", {"event": event["id"]})
            order.status = "fulfilled"
            order.fulfilled_at = timezone.now()
            order.save(update_fields=["status", "fulfilled_at"])

    return JsonResponse({"status": "ok"})


