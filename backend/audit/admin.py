from django.contrib import admin

from .models import AuditLog
from .recorder import form_changes, record


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    """Read-only history. Who may see it is the view_auditlog permission (staff roles)."""

    list_display = ("created_at", "username", "action", "model", "object_repr", "field", "old_value", "new_value")
    list_filter = ("action", "model", "store")
    search_fields = ("object_repr", "username", "field")
    date_hierarchy = "created_at"
    list_select_related = ("store",)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


class AuditedAdminMixin:
    """Logs every save and delete made in this ModelAdmin, its inlines included."""

    def save_model(self, request, obj, form, change):
        changes = form_changes(form) if change else None  # before saving: form.initial is the old state
        super().save_model(request, obj, form, change)
        record(request.user, obj, AuditLog.Action.CHANGE if change else AuditLog.Action.ADD, changes)

    def save_formset(self, request, form, formset, change):
        before = {id(f.instance): form_changes(f) for f in formset.forms if f.instance.pk and f.has_changed()}
        super().save_formset(request, form, formset, change)
        for obj in formset.new_objects:
            record(request.user, obj, AuditLog.Action.ADD)
        for obj, _fields in formset.changed_objects:
            record(request.user, obj, AuditLog.Action.CHANGE, before.get(id(obj)))
        for obj in formset.deleted_objects:
            record(request.user, obj, AuditLog.Action.DELETE)

    def delete_model(self, request, obj):
        record(request.user, obj, AuditLog.Action.DELETE)  # before: afterwards obj has no pk
        super().delete_model(request, obj)

    def delete_queryset(self, request, queryset):
        for obj in queryset:
            record(request.user, obj, AuditLog.Action.DELETE)
        super().delete_queryset(request, queryset)
