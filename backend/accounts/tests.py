from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.db import IntegrityError
from django.test import TestCase

from . import roles


class RolesTests(TestCase):
    def test_all_four_roles_exist_after_migrations(self):
        # Protects: the data migration really creates the groups the rest
        # of the app (admin, cabinet, analytics) will rely on.
        names = set(Group.objects.values_list("name", flat=True))
        self.assertTrue(set(roles.ALL_ROLES) <= names)

    def test_has_role(self):
        user = get_user_model().objects.create_user("tenant1", password="x-Long-pass-123")
        user.groups.add(Group.objects.get(name=roles.TENANT))
        self.assertTrue(user.has_role(roles.TENANT))
        self.assertFalse(user.has_role(roles.ANALYST))

    def test_has_role_rejects_unknown_name(self):
        # Protects against typos like "tennant" silently returning False.
        user = get_user_model().objects.create_user("u1", password="x-Long-pass-123")
        with self.assertRaises(ValueError):
            user.has_role("tennant")


class UserModelTests(TestCase):
    def test_project_uses_custom_user_model(self):
        self.assertEqual(get_user_model()._meta.label, "accounts.User")

    def test_telegram_id_is_unique(self):
        User = get_user_model()
        User.objects.create_user("a", telegram_id=12345)
        with self.assertRaises(IntegrityError):
            User.objects.create_user("b", telegram_id=12345)

    def test_many_users_without_telegram_id(self):
        # NULL is not equal to NULL, so many users may have no Telegram ID.
        User = get_user_model()
        User.objects.create_user("c")
        User.objects.create_user("d")
        self.assertEqual(User.objects.filter(telegram_id__isnull=True).count(), 2)
