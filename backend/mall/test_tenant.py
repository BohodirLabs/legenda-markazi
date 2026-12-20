"""Protects Stage 4's main rule: a tenant sees and edits only their own store.

Each test plays a tenant who tries to reach another store some other way:
the list, a typed URL, a hand-made POST, the store picker, the search box.
"""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts import roles

from .models import Category, Product, Promotion, Store


def admin_url(model, action, *args):
    meta = model._meta
    return reverse(f"admin:{meta.app_label}_{meta.model_name}_{action}", args=args)


class TenantScopeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.own = Store.objects.create(name="Passo", slug="passo")
        cls.other = Store.objects.create(name="Volta", slug="volta")
        cls.own_product = Product.objects.create(store=cls.own, name_uz="Tufli", price=650_000)
        cls.other_product = Product.objects.create(store=cls.other, name_uz="Quloqchin", price=690_000)
        now = timezone.now()
        cls.other_promo = Promotion.objects.create(
            store=cls.other, title_uz="Volta -10%", starts_at=now, ends_at=now + timedelta(days=5),
        )
        cls.tenant = User.objects.create_user("passo_owner", password="x-Long-pass-123", is_staff=True, store=cls.own)
        cls.tenant.groups.add(Group.objects.get(name=roles.TENANT))

    def setUp(self):
        self.client.force_login(self.tenant)

    def assert_hidden(self, response, text):
        """The page must not open and must not leak the other store's data."""
        self.assertNotEqual(response.status_code, 200)
        self.assertNotContains(response, text, status_code=response.status_code)

    # --- what the tenant sees ---

    def test_store_list_shows_only_own_store(self):
        response = self.client.get(admin_url(Store, "changelist"))
        self.assertContains(response, "Passo")
        self.assertNotContains(response, "Volta")

    def test_product_and_promotion_lists_show_only_own_rows(self):
        response = self.client.get(admin_url(Product, "changelist"))
        self.assertContains(response, "Tufli")
        self.assertNotContains(response, "Quloqchin")
        response = self.client.get(admin_url(Promotion, "changelist"))
        self.assertNotContains(response, "Volta -10%")

    def test_store_filter_does_not_list_other_stores(self):
        # Security review 2026-12-21: the sidebar "store" filter named every store.
        for model in (Product, Promotion):
            with self.subTest(model=model.__name__):
                self.assertNotContains(self.client.get(admin_url(model, "changelist")), "Volta")

    def test_own_store_page_opens(self):
        self.assertEqual(self.client.get(admin_url(Store, "change", self.own.pk)).status_code, 200)

    # --- typing another store's id into the URL (the Stage 4 "done" test) ---

    def test_other_store_url_does_not_open(self):
        for url in (
            admin_url(Store, "change", self.other.pk),
            admin_url(Store, "history", self.other.pk),
            admin_url(Product, "change", self.other_product.pk),
            admin_url(Promotion, "change", self.other_promo.pk),
        ):
            with self.subTest(url=url):
                self.assert_hidden(self.client.get(url, follow=False), "Volta")

    # --- sending a form by hand ---

    def test_post_to_other_store_changes_nothing(self):
        self.client.post(admin_url(Product, "change", self.other_product.pk), {
            "store": self.other.pk, "name_uz": "Hacked", "price": 1, "is_available": "on",
        })
        self.other_product.refresh_from_db()
        self.assertEqual(self.other_product.name_uz, "Quloqchin")

    def test_cannot_add_product_to_other_store(self):
        response = self.client.post(admin_url(Product, "add"), {
            "store": self.other.pk, "name_uz": "Planted", "price": 1, "is_available": "on",
        })
        self.assertEqual(response.status_code, 200)  # the form comes back with an error
        self.assertFalse(Product.objects.filter(name_uz="Planted").exists())

    def test_can_add_product_to_own_store(self):
        self.client.post(admin_url(Product, "add"), {
            "store": self.own.pk, "name_uz": "Etik", "price": 900_000, "is_available": "on",
        })
        self.assertTrue(Product.objects.filter(store=self.own, name_uz="Etik").exists())

    def test_cannot_unhide_or_rename_slug(self):
        """Moderation and the web address stay with staff, even if the tenant posts them."""
        self.own.is_hidden = True
        self.own.save()
        page = self.client.get(admin_url(Store, "change", self.own.pk))
        self.assertNotContains(page, 'name="is_hidden"')
        self.assertNotContains(page, 'name="slug"')
        self.client.post(admin_url(Store, "change", self.own.pk), {
            "name": "Passo", "slug": "stolen", "is_hidden": "", "categories": [],
            "photos-TOTAL_FORMS": 0, "photos-INITIAL_FORMS": 0,
            "products-TOTAL_FORMS": 1, "products-INITIAL_FORMS": 1,
            "products-0-id": self.own_product.pk, "products-0-store": self.own.pk,
            "products-0-name_uz": "Tufli", "products-0-price": 640_000, "products-0-is_available": "on",
            "promotions-TOTAL_FORMS": 0, "promotions-INITIAL_FORMS": 0,
        })
        self.own.refresh_from_db()
        self.own_product.refresh_from_db()
        self.assertEqual(self.own_product.price, 640_000)  # the normal edit went through
        self.assertEqual(self.own.slug, "passo")
        self.assertTrue(self.own.is_hidden)

    # --- pickers and searches ---

    def test_store_picker_offers_only_own_store(self):
        response = self.client.get(reverse("admin:autocomplete"), {
            "app_label": "mall", "model_name": "product", "field_name": "store", "term": "",
        })
        names = [r["text"] for r in response.json()["results"]]
        self.assertEqual(names, ["Passo"])

    # --- pages that are not for tenants at all ---

    def test_staff_only_pages_are_forbidden(self):
        for url in (
            admin_url(Category, "changelist"),
            admin_url(get_user_model(), "changelist"),
            admin_url(Store, "add"),
            admin_url(Product, "delete", self.own_product.pk),
        ):
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 403)

    def test_tenant_without_a_store_sees_nothing(self):
        lonely = get_user_model().objects.create_user("new_tenant", password="x-Long-pass-123", is_staff=True)
        lonely.groups.add(Group.objects.get(name=roles.TENANT))
        self.client.force_login(lonely)
        response = self.client.get(admin_url(Store, "changelist"))
        self.assertNotContains(response, "Passo")
        self.assertNotContains(response, "Volta")


class StaffIsNotScopedTests(TestCase):
    """Protects: the scoping touches tenants only."""

    def test_content_manager_who_is_also_tenant_sees_all_stores(self):
        Store.objects.create(name="Passo", slug="passo")
        Store.objects.create(name="Volta", slug="volta")
        user = get_user_model().objects.create_user("cm", password="x-Long-pass-123", is_staff=True)
        user.groups.add(Group.objects.get(name=roles.TENANT), Group.objects.get(name=roles.CONTENT_MANAGER))
        user.user_permissions.add(*Group.objects.get(name=roles.TENANT).permissions.all())
        self.client.force_login(user)
        response = self.client.get(admin_url(Store, "changelist"))
        self.assertContains(response, "Passo")
        self.assertContains(response, "Volta")

    def test_tenant_group_has_no_delete_except_photos(self):
        codenames = set(Group.objects.get(name=roles.TENANT).permissions.values_list("codename", flat=True))
        self.assertEqual({c for c in codenames if c.startswith("delete_")}, {"delete_storephoto"})
        self.assertNotIn("add_store", codenames)
        self.assertIn("change_product", codenames)
