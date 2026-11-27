"""Django settings for the Aditama Swift Browser application.

Values that differ between installations (Swift endpoints, secret key, hosts)
can be provided through environment variables.
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _env_list(name, default):
    return [item.strip() for item in os.environ.get(name, default).split(",") if item.strip()]


# --- Security -------------------------------------------------------------

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "django-insecure-change-me-in-production")
DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"
ALLOWED_HOSTS = _env_list("DJANGO_ALLOWED_HOSTS", "*")

SESSION_ENGINE = "django.contrib.sessions.backends.signed_cookies"
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = False
X_FRAME_OPTIONS = "SAMEORIGIN"

# --- Applications ---------------------------------------------------------

INSTALLED_APPS = (
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "swiftbrowser",
)

MIDDLEWARE = (
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.middleware.http.ConditionalGetMiddleware",
)

ROOT_URLCONF = "swiftbrowser.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [os.path.join(BASE_DIR, "templates")],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# --- Internationalization -------------------------------------------------

USE_TZ = True
TIME_ZONE = os.environ.get("DJANGO_TIME_ZONE", "Asia/Jakarta")
LANGUAGE_CODE = "en-us"

# --- Static files ---------------------------------------------------------

STATIC_URL = "/static/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

# --- OpenStack Swift ------------------------------------------------------

SWIFT_AUTH_URL = os.environ.get("SWIFT_AUTH_URL", "http://192.168.43.47:8080/auth/v1.0")
SWIFT_AUTH_VERSION = int(os.environ.get("SWIFT_AUTH_VERSION", "1"))  # 2 for keystone
SWAUTH_URL = os.environ.get("SWAUTH_URL", "http://192.168.43.47:8080/auth/v2")
STORAGE_URL = os.environ.get("STORAGE_URL", "http://192.168.43.47:8080/v1/")
# Leave empty to build URLs from the incoming request instead.
BASE_URL = os.environ.get("BASE_URL", "http://192.168.43.47:8000")

# --- Logging --------------------------------------------------------------

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
