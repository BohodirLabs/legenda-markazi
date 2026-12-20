"""Admin pages for mall content: superadmin, content manager and tenants.

Tenants (Stage 4) see only their own store, its photos, products and
promotions: see tenancy.py for how that is enforced.
"""

from django.contrib import admin
from django.db import transaction
from django.utils import timezone

from audit.admin import AuditedAdminMixin
from audit.models import AuditLog
from audit.recorder import record

from .models import Category, Floor, MallInfo, Product, Promotion, Store, StorePhoto, Zone
from .tenancy import TenantScopedMixin, _is_tenant


def _set_hidden(hidden: bool):
    """Admin action "Hide" / "Show" for the selected rows, each change written to the audit log."""

    @transaction.atomic  # all rows and their audit rows, or none of them
    def action(modeladmin, request, queryset):
        changed = 0
        for obj in queryset.filter(is_hidden=not hidden):
            obj.is_hidden = hidden
            obj.save(update_fields=["is_hidden"])
            old, new = ("no", "yes") if hidden else ("yes", "no")
            record(request.user, obj, AuditLog.Action.CHANGE, {"is_hidden": (old, new)})
            changed += 1
        modeladmin.message_user(request, f"{changed} {'hidden' if hidden else 'shown'}.")

    action.__name__ = "hide_selected" if hidden else "show_selected"
    action.short_description = "Hide selected (visitors stop seeing them)" if hidden else "Show selected again"
    action.allowed_permissions = ("change",)
    return action


class ModerationActionsMixin:
    """Hide and Show for content managers. Tenants never get them: hiding is moderation."""

    actions = [_set_hidden(True), _set_hidden(False)]

    def get_actions(self, request):
        actions = super().get_actions(request)
        if _is_tenant(request):
            actions.pop("hide_selected", None)
            actions.pop("show_selected", None)
        return actions


@admin.register(MallInfo)
class MallInfoAdmin(AuditedAdminMixin, admin.ModelAdmin):
    list_display = ("name_uz", "address_uz", "opening_hours", "phone")

    # There is exactly one mall: allow adding only once, never deleting.
    def has_add_permission(self, request):
        return super().has_add_permission(request) and not MallInfo.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class ZoneInline(admin.TabularInline):
    model = Zone
    extra = 0
    fields = ("code", "store", "marker_x", "marker_y", "svg_path")
    autocomplete_fields = ("store",)


@admin.register(Floor)
class FloorAdmin(AuditedAdminMixin, admin.ModelAdmin):  # its zone inline is logged too
    list_display = ("number", "name_uz", "name_ru", "width", "height", "zone_count")
    inlines = [ZoneInline]

    @admin.display(description="Zones")
    def zone_count(self, obj):
        return obj.zones.count()


@admin.register(Zone)
class ZoneAdmin(AuditedAdminMixin, admin.ModelAdmin):
    list_display = ("code", "floor", "store")
    list_filter = ("floor",)
    search_fields = ("code", "store__name")
    autocomplete_fields = ("store",)
    list_select_related = ("floor", "store")


@admin.register(Category)
class CategoryAdmin(AuditedAdminMixin, admin.ModelAdmin):  # list_editable saves go through save_model too
    list_display = ("name_uz", "name_ru", "slug", "order")
    list_editable = ("order",)
    search_fields = ("name_uz", "name_ru")
    prepopulated_fields = {"slug": ("name_uz",)}


class StorePhotoInline(TenantScopedMixin, admin.TabularInline):
    model = StorePhoto
    tenant_readonly_fields = ()  # a photo has no is_hidden; the tenant manages their photos
    extra = 0


class ProductInline(TenantScopedMixin, admin.TabularInline):
    model = Product
    extra = 0
    fields = ("name_uz", "name_ru", "price", "is_available", "image", "is_hidden")
    show_change_link = True


class PromotionInline(TenantScopedMixin, admin.StackedInline):
    model = Promotion
    extra = 0
    fields = (("title_uz", "title_ru"), ("starts_at", "ends_at"), "is_hidden")
    show_change_link = True


@admin.register(Store)
class StoreAdmin(ModerationActionsMixin, AuditedAdminMixin, TenantScopedMixin, admin.ModelAdmin):
    store_lookup = "pk"
    # The slug is the store's web address: changing it would break shared links.
    tenant_readonly_fields = ("slug", "is_hidden")
    list_display = ("name", "floor_and_zone", "phone", "is_hidden", "updated_at")
    list_filter = ("is_hidden", "categories", "zone__floor")
    search_fields = ("name", "keywords", "slug")
    prepopulated_fields = {"slug": ("name",)}
    filter_horizontal = ("categories",)
    readonly_fields = ("search_text", "created_at", "updated_at")
    inlines = [StorePhotoInline, ProductInline, PromotionInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "categories", "is_hidden")}),
        ("Description", {"fields": ("description_uz", "description_ru", "keywords")}),
        ("Contacts", {"fields": ("opening_hours", "phone", "telegram", "logo")}),
        ("System", {"classes": ("collapse",), "fields": ("search_text", "created_at", "updated_at")}),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("zone__floor")

    def get_prepopulated_fields(self, request, obj=None):
        # A read-only slug has no input to fill from the name.
        return {} if _is_tenant(request) else super().get_prepopulated_fields(request, obj)

    @admin.display(description="Floor / zone")
    def floor_and_zone(self, obj):
        zone = getattr(obj, "zone", None)
        return f"{zone.floor.number} / {zone.code}" if zone else "—"


@admin.register(Product)
class ProductAdmin(ModerationActionsMixin, AuditedAdminMixin, TenantScopedMixin, admin.ModelAdmin):
    list_display = ("name_uz", "store", "price", "is_available", "is_hidden", "updated_at")
    list_filter = ("is_available", "is_hidden", "store")
    search_fields = ("name_uz", "name_ru", "store__name")
    autocomplete_fields = ("store",)
    list_select_related = ("store",)


@admin.register(Promotion)
class PromotionAdmin(ModerationActionsMixin, AuditedAdminMixin, TenantScopedMixin, admin.ModelAdmin):
    list_display = ("title_uz", "store", "starts_at", "ends_at", "status", "is_hidden")
    list_filter = ("is_hidden", "store")
    search_fields = ("title_uz", "title_ru", "store__name")
    autocomplete_fields = ("store",)
    list_select_related = ("store",)
    date_hierarchy = "starts_at"

    @admin.display(description="Status")
    def status(self, obj):
        now = timezone.now()
        if obj.is_hidden:
            return "hidden"
        if now < obj.starts_at:
            return "scheduled"
        if now >= obj.ends_at:
            return "ended"
        return "active"
