"""
Django settings for the Legenda Mall backend.

All secrets and environment-specific values come from environment variables.
Locally they are read from the `.env` file in the repository root
(see `.env.example`). On Render they are set in the service settings.
"""

import os
import sys
from datetime import timedelta
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# backend/ folder
BASE_DIR = Path(__file__).resolve().parent.parent
# Repository root: the shared .env lives here.
REPO_DIR = BASE_DIR.parent

# Real environment variables win over values in .env (override=False).
load_dotenv(REPO_DIR / ".env", override=False)


def env(name, default=None):
    """Read a required environment variable; fail early with a clear message."""
    value = os.environ.get(name, default)
    if value in (None, ""):
        raise ImproperlyConfigured(f"Set {name} in .env (see .env.example).")
    return value


def env_bool(name, default="False"):
    return os.environ.get(name, default).strip().lower() in ("1", "true", "yes")


SECRET_KEY = env("DJANGO_SECRET_KEY")
DEBUG = env_bool("DJANGO_DEBUG")
ALLOWED_HOSTS = [
    h.strip()
    for h in os.environ.get("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")
    if h.strip()
]
# On Render: its own *.onrender.com address (set by Render, see docs/DEPLOY.md).
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)


# Application definition

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.postgres",  # trigram search (pg_trgm)
    "rest_framework",  # read API for the website and the bot
    "corsheaders",  # lets the site's browser code call the API (typo search)
    # Project apps
    "accounts",
    "mall",
    "audit",  # who changed what (PRD F11)
    "bot",  # Telegram bot (PRD F7, Stage 5)
    "axes",  # login lockout after repeated wrong passwords (Stage 4)
]

# App version, shown by GET /health. VERSION in the repo root is the single source.
_version_file = REPO_DIR / "VERSION"
APP_VERSION = _version_file.read_text(encoding="utf-8").strip() if _version_file.exists() else "unknown"

# Custom user model (accounts.User). Must be set before the first migration.
AUTH_USER_MODEL = "accounts.User"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # serves admin CSS/JS in production
    "corsheaders.middleware.CorsMiddleware",  # before CommonMiddleware
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "axes.middleware.AxesMiddleware",  # last, as django-axes requires
]

# AxesStandaloneBackend comes first: it refuses a locked-out login before the
# password is even checked. ModelBackend then does the normal check.
AUTHENTICATION_BACKENDS = [
    "axes.backends.AxesStandaloneBackend",
    "django.contrib.auth.backends.ModelBackend",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Database: PostgreSQL on Neon (dev and prod are separate databases).
# conn_max_age keeps connections open between requests;
# conn_health_checks reopens them if Neon closed them while idle.

DATABASES = {
    "default": dj_database_url.parse(
        env("DATABASE_URL"),
        conn_max_age=60,
        conn_health_checks=True,
    )
}
# Locally use Neon's direct address (no "-pooler"): the test runner must be able
# to create and drop the test database, which PgBouncer blocks.
# If the "-pooler" address is used (PgBouncer, transaction mode),
# server-side cursors must be off.
if "-pooler." in (DATABASES["default"].get("HOST") or ""):
    DATABASES["default"]["DISABLE_SERVER_SIDE_CURSORS"] = True


# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# Internationalization: Uzbek (Latin) and Russian, Tashkent time.

LANGUAGE_CODE = "uz"
LANGUAGES = [
    ("uz", "O'zbekcha"),
    ("ru", "Русский"),
]
TIME_ZONE = "Asia/Tashkent"
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)

STATIC_URL = "static/"
# `collectstatic` copies admin and DRF files here; WhiteNoise serves them
# compressed, with file names that change when the content changes.
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

# Uploaded images. Locally they are saved to backend/media/ (gitignored);
# in Stage 4 they move to Cloudflare R2.
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# REST API (Django REST Framework): public, read-only.
# The browsable HTML API is only on in DEBUG; production returns JSON only.
# Anonymous requests are rate limited per IP (AGENTS.md: rate limit public endpoints).
REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"]
    + (["rest_framework.renderers.BrowsableAPIRenderer"] if DEBUG else []),
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.AllowAny"],
    # The API is public and read-only: no login at all. DRF's default would accept
    # Basic auth, a second door for password guessing next to the admin login.
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.AnonRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {"anon": "120/min"},
}

# CORS: which websites may call the API from a browser. Only the site itself
# (Vercel domain in production, set in Render). Only GET; only /api/.
CORS_ALLOWED_ORIGINS = [
    o.strip()
    for o in os.environ.get(
        "DJANGO_CORS_ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000"
    ).split(",")
    if o.strip()
]
CORS_URLS_REGEX = r"^/api/.*$"
CORS_ALLOW_METHODS = ["GET", "OPTIONS"]


# Production security (DEBUG=False). Render ends HTTPS at its proxy and
# forwards plain HTTP, telling Django the original scheme in X-Forwarded-Proto.
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    # On by default; CI turns it off because its local API has no TLS.
    SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", "True")
    SECURE_REDIRECT_EXEMPT = [r"^health$"]  # Render's health check calls plain HTTP
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # 1 hour to start with; raise once the deploy is known to be stable.
    SECURE_HSTS_SECONDS = int(os.environ.get("DJANGO_HSTS_SECONDS", "3600"))
    # Not set on purpose: other *.onrender.com subdomains are not ours, and an
    # onrender.com address cannot join the browsers' HSTS preload list.
    SILENCED_SYSTEM_CHECKS = ["security.W005", "security.W021"]
    CSRF_TRUSTED_ORIGINS = [f"https://{h}" for h in ALLOWED_HOSTS if h not in ("localhost", "127.0.0.1")]

# How many proxies sit in front of Django. The rate limit then takes the client
# IP from X-Forwarded-For instead of trusting the whole header (which a client
# can fake). Unset locally (no proxy). 3 on Render: measured 2026-12-20, the header
# arrives as "client, Cloudflare, Render load balancer" (decisions.md). Checked after deploy: docs/DEPLOY.md.
if os.environ.get("DJANGO_NUM_PROXIES"):
    REST_FRAMEWORK["NUM_PROXIES"] = int(os.environ["DJANGO_NUM_PROXIES"])

# Site cache refresh after a save (mall/revalidate.py). Both empty = off (local, tests).
# The secret is shared with the website (Vercel) and never committed.
REVALIDATE_URL = os.environ.get("REVALIDATE_URL", "")
REVALIDATE_SECRET = os.environ.get("REVALIDATE_SECRET", "")
if sys.argv[1:2] == ["test"]:
    # Tests never call a real website, whatever the local .env says
    # (each save would wait up to 3 s for it). Tests that need it use override_settings.
    REVALIDATE_URL = REVALIDATE_SECRET = ""

# The public website, for links in the bot. Not a secret.
SITE_URL = (os.environ.get("SITE_URL") or "https://legenda-mall.vercel.app").rstrip("/")

# Telegram sends this value in a header with every update (bot/views.py).
# Empty or shorter than 32 characters = the webhook answers 404.
TELEGRAM_WEBHOOK_SECRET = os.environ.get("TELEGRAM_WEBHOOK_SECRET", "")

# Login lockout (django-axes), decisions.md 2026-12-21.
# 5 wrong passwords for the same username from the same IP -> that pair waits
# 15 minutes. The pair, not the IP alone: tenants often share the mall's Wi-Fi,
# and one person's typos must not lock out the others. Not the username alone:
# then anyone could lock a tenant out of their own account on purpose.
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = timedelta(minutes=15)
AXES_LOCKOUT_PARAMETERS = [["username", "ip_address"]]
AXES_RESET_ON_SUCCESS = True  # a correct login clears the earlier mistakes
AXES_CLIENT_IP_CALLABLE = "config.client_ip.client_ip"  # same proxy rule as the API rate limit
AXES_COOLOFF_MESSAGE = "Juda ko'p noto'g'ri urinish. 15 daqiqadan keyin qayta urinib ko'ring."
