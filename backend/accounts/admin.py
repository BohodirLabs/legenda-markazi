from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ("Store and Telegram", {"fields": ("store", "telegram_id")}),
    )
    list_display = ("username", "email", "is_staff", "role_names", "store")
    autocomplete_fields = ("store",)
    list_select_related = ("store",)
    list_filter = DjangoUserAdmin.list_filter + ("groups",)

    @admin.display(description="Roles")
    def role_names(self, obj):
        return ", ".join(g.name for g in obj.groups.all())

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("groups")
