"""Protects Stage 4 task "the site cache refreshes on save": a save in the admin
asks the website to refresh exactly the pages that show the change, once per
save, only after the data is committed, and a broken website never breaks the save."""

import json
from unittest import mock

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase, override_settings
from django.urls import reverse

from accounts import roles

from . import revalidate
from .models import Category, Product, Store

SITE = {"REVALIDATE_URL": "http://site.test/api/revalidate", "REVALIDATE_SECRET": "s" * 40}


def admin_url(model, action, *args):
    meta = model._meta
    return reverse(f"admin:{meta.app_label}_{meta.model_name}_{action}", args=args)


@override_settings(**SITE)
class RevalidateOnSaveTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.store = Store.objects.create(name="Passo", slug="passo")
        cls.product = Product.objects.create(store=cls.store, name_uz="Tufli", price=650_000)
        cls.tenant = get_user_model().objects.create_user(
            "passo_owner", password="x-Long-pass-123", is_staff=True, store=cls.store,
        )
        cls.tenant.groups.add(Group.objects.get(name=roles.TENANT))
        cls.boss = get_user_model().objects.create_superuser("boss", password="x-Long-pass-123")

    def sent_after(self, action):
        """Run `action`, commit, and return the tag lists sent to the site."""
        with mock.patch.object(revalidate, "send") as send, self.captureOnCommitCallbacks(execute=True):
            action()
        return [c.args[0] for c in send.call_args_list]

    def test_tenant_price_change_refreshes_only_that_store(self):
        self.client.force_login(self.tenant)
        post = lambda: self.client.post(admin_url(Product, "change", self.product.pk), {  # noqa: E731
            "store": self.store.pk, "name_uz": "Tufli", "price": 640_000, "is_available": "on",
        })
        self.assertEqual(self.sent_after(post), [["store:passo"]])

    def test_one_call_for_a_store_save_with_its_inlines(self):
        self.client.force_login(self.boss)
        prefix = {f"{p}-{k}": v for p in ("photos", "products", "promotions")
                  for k, v in (("TOTAL_FORMS", "0"), ("INITIAL_FORMS", "0"))}
        prefix |= {"products-TOTAL_FORMS": "1", "products-INITIAL_FORMS": "1",
                   "products-0-id": self.product.pk, "products-0-store": self.store.pk,
                   "products-0-name_uz": "Tufli", "products-0-price": "600000", "products-0-is_available": "on"}
        post = lambda: self.client.post(admin_url(Store, "change", self.store.pk),  # noqa: E731
                                        {"name": "Passo Shoes", "slug": "passo"} | prefix)
        sent = self.sent_after(post)
        self.assertEqual(len(sent), 1, sent)
        self.assertEqual(sent[0], ["floors", "promotions", "store:passo", "stores"])

    def test_hide_action_refreshes_the_store_pages(self):
        self.client.force_login(self.boss)
        post = lambda: self.client.post(admin_url(Store, "changelist"), {  # noqa: E731
            "action": "hide_selected", "_selected_action": [self.store.pk],
        })
        self.assertEqual(self.sent_after(post), [["floors", "promotions", "store:passo", "stores"]])

    def test_category_rename_refreshes_the_catalog_and_store_pages(self):
        category = Category.objects.create(name_uz="Kiyim", slug="kiyim")
        self.assertEqual(self.sent_after(lambda: category.save()), [["categories", "stores"]])

    def test_deleting_a_store_with_products_does_not_crash(self):
        self.assertEqual(self.sent_after(lambda: self.store.delete()),
                         [["floors", "promotions", "store:passo", "stores"]])

    def test_a_broken_site_does_not_break_the_save(self):
        self.client.force_login(self.tenant)
        with mock.patch("urllib.request.urlopen", side_effect=OSError("site down")), \
                self.assertLogs("mall.revalidate", "WARNING"), self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(admin_url(Product, "change", self.product.pk), {
                "store": self.store.pk, "name_uz": "Tufli", "price": 630_000, "is_available": "on",
            })
        self.assertEqual(response.status_code, 302)
        self.product.refresh_from_db()
        self.assertEqual(self.product.price, 630_000)

    def test_request_carries_the_secret_and_the_tags(self):
        with mock.patch("urllib.request.urlopen") as urlopen:
            urlopen.return_value.__enter__.return_value.status = 200
            self.assertTrue(revalidate.send(["stores"]))
        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, SITE["REVALIDATE_URL"])
        self.assertEqual(request.get_header("Authorization"), "Bearer " + "s" * 40)
        self.assertEqual(json.loads(request.data), {"tags": ["stores"]})


@override_settings(REVALIDATE_URL="", REVALIDATE_SECRET="")
class RevalidateOffTests(TestCase):
    def test_nothing_is_sent_when_not_configured(self):
        with mock.patch.object(revalidate, "send") as send, self.captureOnCommitCallbacks(execute=True):
            Category.objects.create(name_uz="Kiyim", slug="kiyim")
        send.assert_not_called()


class ConfigCheckTests(TestCase):
    """Protects the startup warning: a broken REVALIDATE_URL or secret is named in
    the log at once, not found an hour later as a stale price (lessons.md 2026-12-24)."""

    GOOD_URL = "https://legenda-mall.vercel.app/api/revalidate"
    GOOD_SECRET = "s" * 43

    def test_good_values_and_both_empty_are_fine(self):
        self.assertEqual(revalidate.config_problems(self.GOOD_URL, self.GOOD_SECRET), [])
        self.assertEqual(revalidate.config_problems("http://localhost:3000/api/revalidate", self.GOOD_SECRET), [])
        self.assertEqual(revalidate.config_problems("", ""), [])

    def test_markdown_link_and_plain_http_are_refused(self):
        pasted = f"[{self.GOOD_URL}]({self.GOOD_URL})"  # what happened live on 2026-12-24
        for url in (pasted, "http://legenda-mall.vercel.app/api/revalidate", self.GOOD_URL + " "):
            with self.subTest(url=url):
                self.assertEqual(len(revalidate.config_problems(url, self.GOOD_SECRET)), 1)

    def test_half_configured_is_reported(self):
        self.assertIn("REVALIDATE_SECRET is empty", revalidate.config_problems(self.GOOD_URL, "")[0])
        self.assertIn("REVALIDATE_URL is empty", revalidate.config_problems("", self.GOOD_SECRET)[0])

    def test_short_or_padded_secret_is_reported(self):
        self.assertIn("shorter than 32", revalidate.config_problems(self.GOOD_URL, "s" * 31)[0])
        self.assertIn("line break", revalidate.config_problems(self.GOOD_URL, self.GOOD_SECRET + "\n")[0])

    @override_settings(REVALIDATE_URL="[https://x.test]", REVALIDATE_SECRET="s" * 20)
    def test_warning_goes_to_the_log_without_the_secret(self):
        with self.assertLogs("mall.revalidate", level="WARNING") as logs:
            revalidate.warn_if_misconfigured()
        self.assertEqual(len(logs.output), 2)
        self.assertNotIn("s" * 20, "\n".join(logs.output))
