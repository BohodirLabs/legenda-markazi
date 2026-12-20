"""Protects PRD F11: every content change made in the admin is in the audit log,
with who, when, the field, the old and the new value; and the log itself cannot be edited."""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from accounts import roles
from mall.models import Category, Product, Store

from .models import AuditLog
from .recorder import as_text


def admin_url(model, action, *args):
    meta = model._meta
    return reverse(f"admin:{meta.app_label}_{meta.model_name}_{action}", args=args)


class AuditLogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.store = Store.objects.create(name="Passo", slug="passo")
        cls.product = Product.objects.create(store=cls.store, name_uz="Tufli", price=650_000)
        cls.tenant = get_user_model().objects.create_user(
            "passo_owner", password="x-Long-pass-123", is_staff=True, store=cls.store,
        )
        cls.tenant.groups.add(Group.objects.get(name=roles.TENANT))
        cls.boss = get_user_model().objects.create_superuser("boss", password="x-Long-pass-123")

    def change_product(self, **fields):
        data = {"store": self.store.pk, "name_uz": "Tufli", "price": 650_000, "is_available": "on"} | fields
        return self.client.post(admin_url(Product, "change", self.product.pk), data)

    def test_tenant_price_change_is_logged_with_old_and_new_value(self):
        self.client.force_login(self.tenant)
        self.change_product(price=640_000)
        row = AuditLog.objects.get()
        self.assertEqual(
            (row.user, row.username, row.action, row.model, row.object_id, row.store, row.field, row.old_value, row.new_value),
            (self.tenant, "passo_owner", "change", "mall.product", str(self.product.pk), self.store, "price", "650000", "640000"),
        )

    def test_one_row_per_changed_field_and_nothing_for_unchanged(self):
        self.client.force_login(self.tenant)
        self.change_product()  # saved without changes
        self.assertFalse(AuditLog.objects.exists())
        self.change_product(price=600_000, name_uz="Teri tufli", is_available="")
        self.assertEqual(
            {(r.field, r.old_value, r.new_value) for r in AuditLog.objects.all()},
            {("price", "650000", "600000"), ("name_uz", "Tufli", "Teri tufli"), ("is_available", "yes", "no")},
        )

    def test_added_product_is_logged(self):
        self.client.force_login(self.tenant)
        self.client.post(admin_url(Product, "add"), {
            "store": self.store.pk, "name_uz": "Etik", "price": 900_000, "is_available": "on",
        })
        row = AuditLog.objects.get()
        self.assertEqual((row.action, row.new_value, row.store), ("add", "Etik", self.store))

    def test_inline_edit_on_store_page_is_logged(self):
        """The tenant edits prices from their store page, through the product inline."""
        self.client.force_login(self.tenant)
        self.client.post(admin_url(Store, "change", self.store.pk), {
            "name": "Passo", "categories": [],
            "photos-TOTAL_FORMS": 0, "photos-INITIAL_FORMS": 0,
            "products-TOTAL_FORMS": 1, "products-INITIAL_FORMS": 1,
            "products-0-id": self.product.pk, "products-0-store": self.store.pk,
            "products-0-name_uz": "Tufli", "products-0-price": 610_000, "products-0-is_available": "on",
            "promotions-TOTAL_FORMS": 0, "promotions-INITIAL_FORMS": 0,
        })
        row = AuditLog.objects.get()
        self.assertEqual((row.model, row.field, row.old_value, row.new_value), ("mall.product", "price", "650000", "610000"))

    def test_related_values_are_logged_by_name(self):
        Category.objects.create(name_uz="Oyoq kiyim", slug="shoes")
        self.client.force_login(self.boss)
        self.client.post(admin_url(Store, "change", self.store.pk), {
            "name": "Passo", "slug": "passo", "categories": [Category.objects.get().pk],
            "photos-TOTAL_FORMS": 0, "photos-INITIAL_FORMS": 0,
            "products-TOTAL_FORMS": 0, "products-INITIAL_FORMS": 1,
            "promotions-TOTAL_FORMS": 0, "promotions-INITIAL_FORMS": 0,
        })
        row = AuditLog.objects.get(field="categories")
        self.assertEqual((row.old_value, row.new_value, row.username), ("", "Oyoq kiyim", "boss"))

    def test_staff_delete_is_logged(self):
        self.client.force_login(self.boss)
        self.client.post(admin_url(Product, "delete", self.product.pk), {"post": "yes"})
        self.assertFalse(Product.objects.exists())
        row = AuditLog.objects.get()
        self.assertEqual((row.action, row.old_value, row.store), ("delete", "Tufli", self.store))

    def test_log_cannot_be_edited_even_by_superuser(self):
        self.client.force_login(self.tenant)
        self.change_product(price=640_000)
        row = AuditLog.objects.get()
        self.client.force_login(self.boss)
        self.assertEqual(self.client.get(admin_url(AuditLog, "changelist")).status_code, 200)
        self.assertEqual(self.client.get(admin_url(AuditLog, "add")).status_code, 403)
        self.assertEqual(self.client.get(admin_url(AuditLog, "delete", row.pk)).status_code, 403)
        self.client.post(admin_url(AuditLog, "change", row.pk), {"new_value": "1"})
        row.refresh_from_db()
        self.assertEqual(row.new_value, "640000")

    def test_tenant_cannot_read_the_log(self):
        self.client.force_login(self.tenant)
        self.assertEqual(self.client.get(admin_url(AuditLog, "changelist")).status_code, 403)


class AuditCoverageTests(TestCase):
    """Security review 2026-12-21: mall info, floors, zones, categories and users were
    changed in the admin without a trace. Now they are logged like stores."""

    @classmethod
    def setUpTestData(cls):
        cls.boss = get_user_model().objects.create_superuser("boss", password="x-Long-pass-123")

    def setUp(self):
        self.client.force_login(self.boss)

    def test_category_rename_is_logged(self):
        category = Category.objects.create(name_uz="Kiyim", name_ru="Одежда", slug="kiyim", order=1)
        self.client.post(admin_url(Category, "change", category.pk),
                         {"name_uz": "Kiyim-kechak", "name_ru": "Одежда", "slug": "kiyim", "order": 1})
        row = AuditLog.objects.get()
        self.assertEqual((row.model, row.field, row.old_value, row.new_value),
                         ("mall.category", "name_uz", "Kiyim", "Kiyim-kechak"))

    def test_role_change_is_logged_without_any_password(self):
        User = get_user_model()
        user = User.objects.create_user("zara_owner", password="x-Long-pass-123", is_staff=True)
        tenant_group = Group.objects.get(name=roles.TENANT)
        response = self.client.post(admin_url(User, "change", user.pk), {
            "username": "zara_owner", "is_active": "on", "is_staff": "on",
            "groups": [tenant_group.pk], "date_joined_0": "2026-12-21", "date_joined_1": "00:00:00",
        })
        self.assertEqual(response.status_code, 302, response.content[:500])
        row = AuditLog.objects.get(field="groups")
        self.assertEqual((row.model, row.old_value, row.new_value), ("accounts.user", "", tenant_group.name))
        for value in AuditLog.objects.values_list("old_value", "new_value"):
            self.assertNotIn("pbkdf2", " ".join(value))


class AsTextTests(TestCase):
    def test_values_become_plain_text(self):
        self.assertEqual(as_text(None), "")
        self.assertEqual(as_text(True), "yes")
        self.assertEqual(as_text(650_000), "650000")
        self.assertEqual(as_text(["b", "a"]), "a, b")
