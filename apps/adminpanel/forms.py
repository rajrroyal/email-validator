from django import forms

from apps.billing.models import CreditPackage
from apps.validation.models import DisposableDomain


class CreditPackageForm(forms.ModelForm):
    class Meta:
        model = CreditPackage
        fields = ["name", "credits_amount", "price_cents", "is_active"]


class DisposableDomainForm(forms.ModelForm):
    class Meta:
        model = DisposableDomain
        fields = ["domain", "source"]


