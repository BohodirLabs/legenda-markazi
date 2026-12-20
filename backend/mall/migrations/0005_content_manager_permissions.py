"""Data migration: what the content manager role may do (Stage 4, PRD roles).

Content managers view, add and change all mall content and read the audit
log. They delete nothing but photos: hiding (`is_hidden`) is how content is
taken down, so its history stays. Users and roles stay with the superadmin.
"""

from django.contrib.auth.management import create_permissions
from django.db import migrations

CONTENT_MODELS = ["store", "product", "promotion", "storephoto", "category", "floor", "zone", "mallinfo"]
PERMISSIONS = [
    *(f"{action}_{model}" for model in CONTENT_MODELS for action in ("view", "add", "change")),
    "delete_storephoto",
]


def _ensure_permissions(apps):
    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, apps=apps, verbosity=0)
        app_config.models_module = None


def grant(apps, schema_editor):
    _ensure_permissions(apps)
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    group, _ = Group.objects.get_or_create(name="content_manager")
    mall = Permission.objects.filter(content_type__app_label="mall", codename__in=PERMISSIONS)
    audit = Permission.objects.filter(content_type__app_label="audit", codename="view_auditlog")
    assert mall.count() == len(PERMISSIONS) and audit.count() == 1, "a permission is missing"
    group.permissions.add(*mall, *audit)


def revoke(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    group = Group.objects.filter(name="content_manager").first()
    if group:
        group.permissions.clear()


class Migration(migrations.Migration):

    dependencies = [
        ("mall", "0004_tenant_permissions"),
        ("audit", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(grant, revoke),
    ]
