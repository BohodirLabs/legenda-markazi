"""Protects Stage 4 task "login rate limit": guessing a password in the admin
stops after 5 tries, but one person's mistakes never lock out somebody else."""

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import RequestFactory, SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from config.client_ip import client_ip

PASSWORD = "x-Long-pass-123"
BEHIND_RENDER = {**settings.REST_FRAMEWORK, "NUM_PROXIES": 3}


class LoginLockoutTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.tenant = User.objects.create_user("passo", password=PASSWORD, is_staff=True)
        cls.other = User.objects.create_user("zara", password=PASSWORD, is_staff=True)

    def login(self, username, password, ip="203.0.113.7", **headers):
        return self.client.post(
            reverse("admin:login"),
            {"username": username, "password": password, "next": "/admin/"},
            REMOTE_ADDR=ip,
            **headers,
        )

    def fail(self, times, username="passo", **kwargs):
        for _ in range(times):
            self.login(username, "wrong-password", **kwargs)

    def assertLoggedIn(self, response):
        self.assertEqual(response.status_code, 302, "a correct login redirects to the admin")
        self.client.logout()

    def test_four_mistakes_still_let_the_right_password_in(self):
        self.fail(4)
        self.assertLoggedIn(self.login("passo", PASSWORD))

    def test_after_five_mistakes_even_the_right_password_is_refused(self):
        self.fail(5)
        response = self.login("passo", PASSWORD)
        self.assertEqual(response.status_code, 429)
        self.assertContains(response, "15 daqiqadan keyin", status_code=429)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_a_correct_login_clears_earlier_mistakes(self):
        self.fail(4)
        self.assertLoggedIn(self.login("passo", PASSWORD))
        self.fail(4)
        self.assertLoggedIn(self.login("passo", PASSWORD))

    def test_another_user_on_the_same_wifi_is_not_locked_out(self):
        self.fail(5)
        self.assertLoggedIn(self.login("zara", PASSWORD))

    def test_the_owner_from_another_ip_is_not_locked_out(self):
        self.fail(5, ip="198.51.100.20")
        self.assertLoggedIn(self.login("passo", PASSWORD, ip="203.0.113.7"))

    @override_settings(REST_FRAMEWORK=BEHIND_RENDER)
    def test_behind_render_a_faked_header_does_not_dodge_the_lockout(self):
        # Every request reaches Django from the same load balancer address. The real
        # client is 3rd from the right; the attacker changes only what is left of it.
        for fake in range(5):
            self.login("passo", "wrong-password", ip="10.0.0.1",
                       HTTP_X_FORWARDED_FOR=f"1.1.1.{fake}, 203.0.113.7, 172.68.1.1, 10.0.0.1")
        response = self.login("passo", PASSWORD, ip="10.0.0.1",
                              HTTP_X_FORWARDED_FOR="9.9.9.9, 203.0.113.7, 172.68.1.1, 10.0.0.1")
        self.assertEqual(response.status_code, 429)

    @override_settings(REST_FRAMEWORK=BEHIND_RENDER)
    def test_behind_render_visitors_are_told_apart(self):
        # Without the proxy rule all of them would share 10.0.0.1 and lock each other out.
        self.fail(5, ip="10.0.0.1", HTTP_X_FORWARDED_FOR="198.51.100.20, 172.68.1.1, 10.0.0.1")
        response = self.login("passo", PASSWORD, ip="10.0.0.1",
                              HTTP_X_FORWARDED_FOR="203.0.113.7, 172.68.1.1, 10.0.0.1")
        self.assertLoggedIn(response)


class ClientIpTests(SimpleTestCase):
    def request(self, xff=None):
        headers = {"HTTP_X_FORWARDED_FOR": xff} if xff else {}
        return RequestFactory().get("/", REMOTE_ADDR="10.0.0.1", **headers)

    def test_without_proxies_the_header_is_ignored(self):
        self.assertEqual(client_ip(self.request("1.2.3.4")), "10.0.0.1")

    @override_settings(REST_FRAMEWORK=BEHIND_RENDER)
    def test_behind_proxies_the_address_our_proxies_saw_is_used(self):
        self.assertEqual(client_ip(self.request("6.6.6.6, 203.0.113.7, 172.68.1.1, 10.0.0.1")), "203.0.113.7")

    @override_settings(REST_FRAMEWORK=BEHIND_RENDER)
    def test_a_short_header_falls_back_to_its_first_address(self):
        self.assertEqual(client_ip(self.request("203.0.113.7")), "203.0.113.7")
        self.assertEqual(client_ip(self.request()), "10.0.0.1")
