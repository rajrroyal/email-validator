from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserCreditWallet
from apps.users.models import User


@receiver(post_save, sender=User)
def create_wallet(sender, instance: User, created: bool, **kwargs) -> None:
    if created:
        UserCreditWallet.objects.get_or_create(user=instance)


