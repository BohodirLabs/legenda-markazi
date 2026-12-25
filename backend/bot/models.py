from django.db import models


class BotUser(models.Model):
    """A person who chose a language in the bot. No name or phone is kept."""

    class Language(models.TextChoices):
        UZ = "uz", "O'zbekcha"
        RU = "ru", "Русский"

    telegram_id = models.BigIntegerField(primary_key=True)
    language = models.CharField(max_length=2, choices=Language)

    def __str__(self):
        return str(self.telegram_id)


class ProcessedUpdate(models.Model):
    """A Telegram update that was already handled.

    Telegram sends an update again when it gets no 200 in time (for example
    while Render wakes up). The primary key makes the second copy visible, and the
    saved reply answers it: the first answer may never have arrived.
    """

    update_id = models.BigIntegerField(primary_key=True)
    reply = models.JSONField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.update_id)
