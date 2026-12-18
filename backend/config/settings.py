"""
Django settings for the Legenda Mall backend.

All secrets and environment-specific values come from environment variables.
Locally they are read from the `.env` file in the repository root
(see `.env.example`). On Render they are set in the service settings.
"""

import os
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
]

# App version, shown by GET /health. VERSION in the repo root is the single source.
_version_file = REPO_DIR / "VERSION"
APP_VERSION = _version_file.read_text(encoding="utf-8").strip() if _version_file.exists() else "unknown"

# Custom user model (accounts.User). Must be set before the first migration.
AUTH_USER_MODEL = "accounts.User"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",  # before CommonMiddleware
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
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
