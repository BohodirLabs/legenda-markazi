"""Protects image uploads: only real JPG, PNG or WebP files up to 5 MB are saved.

The files go through the admin form, like a real tenant's upload, and into a
temporary folder that is deleted afterwards.
"""

import shutil
import tempfile
from io import BytesIO
from pathlib import Path

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import models
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from PIL import Image

from accounts import roles

from .models import MallInfo, Product, Promotion, Store, StorePhoto
from .validators import MAX_IMAGE_MB, validate_image_upload

MB = 1024 * 1024


def image_bytes(fmt="PNG"):
    buffer = BytesIO()
    Image.new("RGB", (4, 4), "red").save(buffer, fmt)
    return buffer.getvalue()


def upload(name="photo.png", content=None, content_type="image/png"):
    return SimpleUploadedFile(name, image_bytes() if content is None else content, content_type)


class ImageRuleTests(SimpleTestCase):
    def assert_rejected(self, file, code):
        with self.assertRaises(ValidationError) as caught:
            validate_image_upload(file)
        self.assertEqual(caught.exception.code, code)

    def test_allowed_types_pass(self):
        for name, fmt in (("a.jpg", "JPEG"), ("a.JPEG", "JPEG"), ("a.png", "PNG"), ("a.webp", "WEBP")):
            with self.subTest(name=name):
                validate_image_upload(upload(name, image_bytes(fmt)))

    def test_other_content_is_rejected_whatever_its_name_says(self):
        cases = {
            "gif": image_bytes("GIF"),
            "html": b"<script>alert(1)</script>",
            "svg": b'<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)"/>',
            "empty": b"",
        }
        for label, content in cases.items():
            with self.subTest(content=label):
                self.assert_rejected(upload("photo.png", content), "image_type")

    def test_name_must_match_the_content(self):
        for name in ("photo.html", "photo.jpg", "photo"):
            with self.subTest(name=name):
                self.assert_rejected(upload(name, image_bytes("PNG")), "image_extension")

    def test_size_limit_is_exact(self):
        # Bytes after the end of a PNG are ignored, so padding keeps it a valid image.
        limit = MAX_IMAGE_MB * MB
        validate_image_upload(upload(content=image_bytes().ljust(limit, b"\0")))
        self.assert_rejected(upload(content=image_bytes().ljust(limit + 1, b"\0")), "image_too_large")

    def test_file_is_rewound_for_the_storage(self):
        file = upload()
        validate_image_upload(file)
        self.assertEqual(file.tell(), 0)

    def test_every_image_field_has_the_rules(self):
        # A new image field without the validator fails here.
        for model in (MallInfo, Store, StorePhoto, Product, Promotion):
            for field in model._meta.get_fields():
                if isinstance(field, models.FileField):
                    with self.subTest(field=str(field)):
                        self.assertIn(validate_image_upload, field.validators)


class TenantUploadTests(TestCase):
    """The same rules through the admin page a tenant uses."""

    @classmethod
    def setUpTestData(cls):
        cls.store = Store.objects.create(name="Passo", slug="passo")
        cls.product = Product.objects.create(store=cls.store, name_uz="Tufli", price=650_000)
        cls.tenant = get_user_model().objects.create_user(
            "passo_owner", password="x-Long-pass-123", is_staff=True, store=cls.store
        )
        cls.tenant.groups.add(Group.objects.get(name=roles.TENANT))

    def setUp(self):
        media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, media, ignore_errors=True)
        settings = override_settings(MEDIA_ROOT=media)
        settings.enable()
        self.addCleanup(settings.disable)
        self.client.force_login(self.tenant)

    def save_product(self, price=650_000, **files):
        url = reverse("admin:mall_product_change", args=[self.product.pk])
        data = {"store": self.store.pk, "name_uz": "Tufli", "name_ru": "", "price": price, "is_available": "on"}
        response = self.client.post(url, {**data, **files})
        self.product.refresh_from_db()
        return response

    def test_good_image_is_saved_whole(self):
        content = image_bytes()
        self.assertEqual(self.save_product(image=upload(content=content)).status_code, 302)
        self.assertEqual(Path(self.product.image.path).read_bytes(), content)

    def test_bad_images_are_refused_with_a_message(self):
        too_large = image_bytes().ljust(MAX_IMAGE_MB * MB + 1, b"\0")
        cases = (
            (upload(content=too_large), "larger than 5 MB"),
            (upload("photo.gif", image_bytes("GIF"), "image/gif"), "Upload a JPG, PNG or WebP image."),
        )
        for file, message in cases:
            with self.subTest(message=message):
                self.assertContains(self.save_product(image=file), message)
                self.assertFalse(self.product.image)

    def test_price_can_change_when_the_old_image_file_is_lost(self):
        # Render Free loses uploaded files on deploy; the database still names them.
        self.save_product(image=upload())
        Path(self.product.image.path).unlink()
        self.assertEqual(self.save_product(price=700_000).status_code, 302)
        self.assertEqual(self.product.price, 700_000)
