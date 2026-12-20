"""Audit log (PRD F11): who changed what, when, the old and the new value.

One row per changed field, so "every price change of Passo" is a simple filter.
Rows are only ever added: nobody edits or deletes them, not even a superadmin
in the admin (audit/admin.py). Names are copied into the row, so the history
still reads correctly after a user or a store is deleted.
"""

from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    class Action(models.TextChoices):
        ADD = "add", "Added"
        CHANGE = "change", "Changed"
        DELETE = "delete", "Deleted"

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="+")
    username = models.CharField(max_length=150)
    action = models.CharField(max_length=10, choices=Action.choices)
    model = models.CharField(max_length=100, help_text='App and model, e.g. "mall.product"')
    object_id = models.CharField(max_length=64)
    object_repr = models.CharField(max_length=200)
    store = models.ForeignKey("mall.Store", on_delete=models.SET_NULL, null=True, blank=True, related_name="+")
    field = models.CharField(max_length=100, blank=True)
    old_value = models.TextField(blank=True)
    new_value = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        indexes = [models.Index(fields=["store", "-created_at"])]

    def __str__(self):
        return f"{self.username} {self.action} {self.object_repr}"
