"""Writing audit rows. The admin calls these today; the Telegram bot (Stage 5) will too."""

from datetime import date, datetime
from decimal import Decimal

from django.db.models import Model, QuerySet
from django.db.models.fields.files import FieldFile
from django.forms import ModelChoiceField, ModelMultipleChoiceField

from .models import AuditLog


def _store_of(obj):
    from mall.models import Store  # late import: audit must not depend on mall at load time

    if isinstance(obj, Store):
        return obj
    return getattr(obj, "store", None)


def as_text(value) -> str:
    """A stored value as plain text: '650000', 'Passo', 'Kiyim, Oyoq kiyim', '' for empty."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, (QuerySet, list, tuple, set)):
        return ", ".join(sorted(as_text(v) for v in value))
    if isinstance(value, FieldFile):
        return value.name or ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (Model, Decimal, int, float, str)):
        return str(value)
    return getattr(value, "name", None) or str(value)  # an uploaded file has a name


def _initial_as_text(form, name) -> str:
    """form.initial keeps ids for related fields: turn them back into names."""
    value = form.initial.get(name)
    field = form.fields.get(name)
    if isinstance(field, ModelMultipleChoiceField):
        return as_text(field.queryset.model._default_manager.filter(pk__in=list(value or [])))
    if isinstance(field, ModelChoiceField) and value is not None and not isinstance(value, Model):
        return as_text(field.queryset.model._default_manager.filter(pk=value).first())
    return as_text(value)


def form_changes(form) -> dict[str, tuple[str, str]]:
    """{field: (old, new)} for the fields a bound ModelForm changed. Call before saving."""
    changes = {}
    for name in form.changed_data:
        old, new = _initial_as_text(form, name), as_text(form.cleaned_data.get(name))
        if old != new:
            changes[name] = (old, new)
    return changes


def record(user, obj, action, changes=None):
    """Write the rows for one add, change or delete. Nothing is written for a change with no changes."""
    if action == AuditLog.Action.CHANGE and not changes:
        return []
    base = {
        "user": user if getattr(user, "pk", None) else None,
        "username": getattr(user, "username", "") or "system",
        "action": action,
        "model": obj._meta.label_lower,
        "object_id": str(obj.pk),
        "object_repr": str(obj)[:200],
        "store": _store_of(obj),
    }
    if action == AuditLog.Action.CHANGE:
        rows = [AuditLog(**base, field=f, old_value=old, new_value=new) for f, (old, new) in changes.items()]
    elif action == AuditLog.Action.ADD:
        rows = [AuditLog(**base, new_value=base["object_repr"])]
    else:
        rows = [AuditLog(**base, old_value=base["object_repr"])]
    return AuditLog.objects.bulk_create(rows)
