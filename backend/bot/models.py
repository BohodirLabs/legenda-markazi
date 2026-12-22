from django.db import models


class ProcessedUpdate(models.Model):
    """A Telegram update that was already handled.

    Telegram sends an update again when it gets no 200 in time (for example
    while Render wakes up). The primary key makes the second copy visible.
    """

    update_id = models.BigIntegerField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.update_id)
