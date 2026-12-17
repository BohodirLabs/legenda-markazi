from django.contrib.auth.models import AbstractUser
from django.db import models

from . import roles


class User(AbstractUser):
    """Portal user: staff, tenants and analysts.

    A custom user model is created before the first migration on purpose:
    swapping it later is very hard in Django.
    The link to a store (`store`) is added once the Store model exists.
    """

    telegram_id = models.BigIntegerField(
        "Telegram ID",
        null=True,
        blank=True,
        unique=True,
        help_text="Lets a tenant use the bot later (F8a). Empty for most users.",
    )

    def has_role(self, role: str) -> bool:
        if role not in roles.ALL_ROLES:
            raise ValueError(f"Unknown role: {role}")
        return self.groups.filter(name=role).exists()
