import requests
from django.conf import settings
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.billing.models import UserCreditWallet
from apps.validation.models import EmailValidationRequest, UsageLog

from .serializers import EmailValidationSerializer
from .models import APIKey


class EmailValidationView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        api_key_header = request.headers.get("X-API-Key", "")
        if "." not in api_key_header:
            return Response({"error": "API key missing"}, status=401)
        prefix, secret = api_key_header.split(".", 1)
        api_key = APIKey.objects.filter(prefix=prefix, user=request.user, is_active=True).first()
        if not api_key or not api_key.verify(secret):
            return Response({"error": "Invalid API key"}, status=403)
        api_key.mark_used()

        serializer = EmailValidationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        wallet, _ = UserCreditWallet.objects.get_or_create(user=request.user)
        if wallet.current_credits <= 0:
            return Response({"error": "INSUFFICIENT_CREDITS"}, status=402)

        validated = serializer.validated_data
        email_request = EmailValidationRequest.objects.create(
            user=request.user,
            email=validated["email"],
            source="api",
            ip_address=validated["ip_address"],
        )

        # Call FastAPI service
        try:
            response = requests.post(
                f"{settings.FASTAPI_URL}/validate-email",
                json={"email": validated["email"], "ip": validated["ip_address"], "request_id": email_request.id},
                headers={"X-API-Secret": settings.API_SHARED_SECRET},
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()
        except requests.RequestException as exc:
            return Response({"error": "validator_unavailable", "detail": str(exc)}, status=503)
        wallet.apply_credit(-1, "Email validation", {"request_id": email_request.id})
        email_request.status = "completed"
        email_request.save(update_fields=["status"])

        UsageLog.objects.create(
            user=request.user,
            api_key=api_key,
            email=validated["email"],
            credits_used=1,
            ip_address=validated["ip_address"],
            status=data.get("final_status", "pending"),
        )
        return Response(data)


