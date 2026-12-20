"""Protects Stage 4 task 3: the content manager can hide content, visitors stop
seeing it, every hide is in the audit log, and tenants cannot hide or un-hide."""

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from accounts import roles
from audit.models import AuditLog

from .models import Category, Floor, Product, Store


def admin_url(model, action, *args):
    meta = model._meta
    return reverse(f"admin:{meta.app_label}_{meta.model_name}_{action}", args=args)


def user_with(role, **extra):
    user = get_user_model().objects.create_user(role, password="x-Long-pass-123", is_staff=True, **extra)
    user.groups.add(Group.objects.get(name=role))
    return user


class ContentManagerTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.store = Store.objects.create(name="Passo", slug="passo")
        cls.product = Product.objects.create(store=cls.store, name_uz="Tufli", price=650_000)
        cls.manager = user_with(roles.CONTENT_MANAGER)

    def setUp(self):
        self.client.force_login(self.manager)

    def hide(self, model, *objs, action="hide_selected"):
        return self.client.post(admin_url(model, "changelist"), {
            "action": action, "_selected_action": [o.pk for o in objs],
        })

    def test_manager_opens_content_pages_but_not_users(self):
        for model in (Store, Product, Category, Floor, AuditLog):
            with self.subTest(model=model.__name__):
                self.assertEqual(self.client.get(admin_url(model, "changelist")).status_code, 200)
        self.assertEqual(self.client.get(admin_url(get_user_model(), "changelist")).status_code, 403)

    def test_hidden_store_disappears_from_the_site_api(self):
        self.assertEqual(self.client.get("/api/v1/stores/passo").status_code, 200)
        self.hide(Store, self.store)
        self.store.refresh_from_db()
        self.assertTrue(self.store.is_hidden)
        self.assertEqual(self.client.get("/api/v1/stores/passo").status_code, 404)

    def test_hide_is_logged_and_show_brings_it_back(self):
        self.hide(Product, self.product)
        self.hide(Product, self.product, action="show_selected")
        self.product.refresh_from_db()
        self.assertFalse(self.product.is_hidden)
        self.assertEqual(
            [(r.username, r.field, r.old_value, r.new_value) for r in AuditLog.objects.order_by("id")],
            [("content_manager", "is_hidden", "no", "yes"), ("content_manager", "is_hidden", "yes", "no")],
        )

    def test_hiding_twice_logs_once(self):
        self.hide(Product, self.product)
        self.hide(Product, self.product)
        self.assertEqual(AuditLog.objects.count(), 1)

    def test_manager_cannot_delete_a_store(self):
        self.assertEqual(self.client.get(admin_url(Store, "delete", self.store.pk)).status_code, 403)


class TenantCannotModerateTests(TestCase):
    def test_tenant_has_no_hide_actions_and_posting_one_does_nothing(self):
        store = Store.objects.create(name="Passo", slug="passo", is_hidden=True)
        self.client.force_login(user_with(roles.TENANT, store=store))
        page = self.client.get(admin_url(Store, "changelist"))
        self.assertNotContains(page, "hide_selected")
        self.assertNotContains(page, "show_selected")
        self.client.post(admin_url(Store, "changelist"), {"action": "show_selected", "_selected_action": [store.pk]})
        store.refresh_from_db()
        self.assertTrue(store.is_hidden)
        self.assertFalse(AuditLog.objects.exists())
