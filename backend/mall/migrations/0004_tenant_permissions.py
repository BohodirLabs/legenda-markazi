"""Data migration: what the tenant role may do (Stage 4).

Tenants view and change their store, and add and change its products,
promotions and photos; they may delete a photo. No other deletes: hiding is
the content manager's job (`is_hidden`). Which rows they see is limited to
their own store in mall/tenancy.py.

Permissions are normally created after all migrations run, so on a fresh
database they do not exist yet here: create_permissions makes them first.
"""

from django.contrib.auth.management import create_permissions
from django.db import migrations

TENANT_PERMISSIONS = [
    "view_store", "change_store",
    "view_product", "add_product", "change_product",
    "view_promotion", "add_promotion", "change_promotion",
    "view_storephoto", "add_storephoto", "change_storephoto", "delete_storephoto",
]


def grant(apps, schema_editor):
    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, apps=apps, verbosity=0)
        app_config.models_module = None
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    tenant, _ = Group.objects.get_or_create(name="tenant")
    perms = Permission.objects.filter(content_type__app_label="mall", codename__in=TENANT_PERMISSIONS)
    assert perms.count() == len(TENANT_PERMISSIONS), "a mall permission is missing"
    tenant.permissions.add(*perms)


def revoke(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    tenant = Group.objects.filter(name="tenant").first()
    if tenant:
        tenant.permissions.remove(
            *Permission.objects.filter(content_type__app_label="mall", codename__in=TENANT_PERMISSIONS)
        )


class Migration(migrations.Migration):

    dependencies = [
        ("mall", "0003_store_store_search_trgm"),
        ("accounts", "0003_user_store"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.RunPython(grant, revoke),
    ]
