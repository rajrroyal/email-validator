from __future__ import annotations

from typing import Callable

from django.http import HttpRequest, JsonResponse
from django.utils.deprecation import MiddlewareMixin

from apps.billing.models import UserCreditWallet


class CreditUsageMiddleware(MiddlewareMixin):
    """
    Ensures authenticated API requests have credits available.
    Only inspects `request.path` starting with `/api/`.
    """

    def process_request(self, request: HttpRequest) -> JsonResponse | None:
        if not request.path.startswith("/api/"):
            return None
        if not request.user.is_authenticated:
            return None
        wallet, _ = UserCreditWallet.objects.get_or_create(user=request.user)
        if wallet.current_credits <= 0:
            return JsonResponse({"error": "INSUFFICIENT_CREDITS"}, status=402)
        request.wallet = wallet
        return None

    def process_view(
        self,
        request: HttpRequest,
        view_func: Callable,
        view_args: list,
        view_kwargs: dict,
    ):
        return None


