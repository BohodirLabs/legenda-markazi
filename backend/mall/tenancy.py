"""Tenant scoping for the admin: a tenant sees and edits only their own store.

Two layers protect a store (ARCHITECTURE.md 5.4, STAGES.md Stage 4):

1. Model permissions (migration 0004): which kinds of objects the tenant group
   may view, add or change at all. Tenants get no "delete" and no access to
   floors, zones, categories, users or the mall info.
2. Row scoping (this mixin): inside those kinds, every query is filtered to
   the tenant's own store. Django admin loads an object for its change page
   through get_queryset(), so another store's object "does not exist" for a
   tenant, even when they type its id into the URL.

Moderation fields stay read-only for tenants: `is_hidden` is set by the content
manager, and a tenant must not be able to un-hide what was hidden.
"""

from accounts import roles

from .models import Store


def is_tenant(user) -> bool:
    """A tenant and nothing more powerful. Staff roles are never scoped."""
    if not user.is_authenticated or user.is_superuser:
        return False
    names = set(user.groups.values_list("name", flat=True))
    return roles.TENANT in names and not names & {roles.SUPERADMIN, roles.CONTENT_MANAGER}


def _is_tenant(request) -> bool:
    # Several admin hooks ask on every page; look the groups up once per request.
    if not hasattr(request, "_is_tenant"):
        request._is_tenant = is_tenant(request.user)
    return request._is_tenant


class TenantScopedMixin:
    """For ModelAdmin and inline classes of Store and of models with a `store` foreign key."""

    store_lookup = "store"  # path from this model to the store's id; "pk" for Store itself
    tenant_readonly_fields = ("is_hidden",)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        if not _is_tenant(request):
            return queryset
        if request.user.store_id is None:
            return queryset.none()  # a tenant not linked to a store yet sees nothing
        return queryset.filter(**{self.store_lookup: request.user.store_id})

    def get_readonly_fields(self, request, obj=None):
        fields = tuple(super().get_readonly_fields(request, obj))
        if _is_tenant(request):
            fields += tuple(f for f in self.tenant_readonly_fields if f not in fields)
        return fields

    def get_list_filter(self, request):
        # The "store" filter lists every store, hidden ones included: a tenant
        # only has their own, so the filter is dropped for them.
        filters = tuple(super().get_list_filter(request))
        return tuple(f for f in filters if f != "store") if _is_tenant(request) else filters

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # The store picker offers only the tenant's store, and the form rejects
        # any other id sent by hand (the queryset is what the form validates against).
        if db_field.name == "store" and _is_tenant(request):
            kwargs["queryset"] = Store.objects.filter(pk=request.user.store_id)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
