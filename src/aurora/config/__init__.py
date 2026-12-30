import tempfile
import uuid

from smart_env import SmartEnv


def parse_bookmarks(value: str) -> str:
    return "".join(value.split(r"\n"))


def parse_emails(value: str) -> list[tuple[str, str]]:
    admins = value.split(",")
    return [(a.split("@")[0].strip(), a.strip()) for a in admins if a.strip()]


def setting(anchor: str) -> str:
    return f"@see https://docs.djangoproject.com/en/5.2/ref/settings#{anchor}"


OPTIONS = {
    "ADMINS": (parse_emails, ""),
    "ADMIN_SYNC_CONFIG": (str, "admin_sync.conf.DjangoConstance"),
    "ADMIN_SYNC_LOCAL_ADMIN_URL": (str, ""),
    "ADMIN_SYNC_REMOTE_ADMIN_URL": (str, ""),
    "ADMIN_SYNC_REMOTE_SERVER": (str, ""),
    "ALLOWED_HOSTS": (list, ["*"]),
    "AZURE_AUTHORITY_HOST": (str, ""),
    "AZURE_CLIENT_ID": (str, ""),
    "AZURE_CLIENT_SECRET": (str, ""),
    "AZURE_POLICY_NAME": (str, ""),
    "AZURE_TENANT_ID": (str, ""),
    "AZURE_TRANSLATOR_KEY": (str, ""),
    "AZURE_TRANSLATOR_LOCATION": (str, ""),
    "BROKER_URL": (str, "amqp://guest:guest@broker-url:5672/"),
    "CELERY_BROKER_URL": (str, "amqp://guest:guest@broker-url:5672/"),
    "CACHE_DEFAULT": (str, "locmemcache://", "", True),
    "CAPTCHA_TEST_MODE": (bool, "false"),
    "CHANNEL_LAYER": (str, "locmemcache://", True),
    "CONSTANCE_DATABASE_CACHE_BACKEND": (str, ""),
    "CORS_ALLOWED_ORIGINS": (list, []),
    "CRONTAB_REDIS_URL": (str, ""),
    "CSP_REPORT_ONLY": (bool, False, True),
    "CSRF_COOKIE_NAME": (str, "aurora"),
    "CSRF_COOKIE_SECURE": (bool, True, False),
    "CSRF_TRUSTED_ORIGINS": (list, [], []),
    "DATABASE_URL": (str, "psql://postgres:@postgres:5432/aurora", True),
    "DEBUG": (bool, False),
    "DEBUG_PROPAGATE_EXCEPTIONS": (bool, False),
    "DEFAULT_FILE_STORAGE": (str, "django.core.files.storage.FileSystemStorage"),
    "DJANGO_ADMIN_URL": (str, f"{uuid.uuid4().hex}", True),
    "EMAIL_BACKEND": (str, "anymail.backends.mailjet.EmailBackend"),
    "EMAIL_FROM_EMAIL": (str, ""),
    "EMAIL_HOST": (str, ""),
    "EMAIL_HOST_PASSWORD": (str, ""),
    "EMAIL_HOST_USER": (str, ""),
    "EMAIL_PORT": (int, 587),
    "EMAIL_SUBJECT_PREFIX": (str, "[Aurora]"),
    "EMAIL_TIMEOUT": (int, 30),
    "EMAIL_USE_LOCALTIME": (bool, False),
    "EMAIL_USE_SSL": (bool, False),
    "EMAIL_USE_TLS": (bool, True),
    "EXTRA_AUTHENTICATION_BACKENDS": (list, []),
    "EXTRA_INSTALLED_APPS": (list, []),
    "EXTRA_MIDDLEWARES": (list, []),
    "FERNET_KEY": (str, "", uuid.uuid4().hex, True),
    "FRONT_DOOR_ALLOWED_PATHS": (str, ".*"),
    "FRONT_DOOR_ENABLED": (bool, False),
    "FRONT_DOOR_LOG_LEVEL": (str, "ERROR"),
    "FRONT_DOOR_TOKEN": (str, uuid.uuid4()),
    "GRAPH_API_ENABLED": (bool, False),
    "INTERNAL_IPS": (list, [], ["127.0.0.1", "localhost"]),
    "JWT_LEEWAY": (int, 0),
    "LANGUAGE_CODE": (str, "en-us"),
    "LOG_LEVEL": (str, "ERROR"),
    "LOG_HANDLER": (list, "console"),
    "MAILJET_API_KEY": (str, ""),
    "MAILJET_SECRET_KEY": (str, ""),
    "MATOMO_ID": (str, "", "", False),
    "MATOMO_SITE": (str, "https://unisitetracker.unicef.io/"),
    "MEDIA_ROOT": (str, f"{tempfile.gettempdir()}/media/"),
    "MIGRATION_LOCK_KEY": (str, "django-migrations"),
    "PRODUCTION_SERVER": (str, ""),
    "PRODUCTION_TOKEN": (str, ""),
    "ROOT_KEY": (str, ""),
    "ROOT_TOKEN": (str, ""),
    "SECRET_KEY": (str, "", "", True),
    "SECURE_CONTENT_TYPE_NOSNIFF": (bool, True, setting("secure-content-type-nosniff")),
    "SECURE_HSTS_INCLUDE_SUBDOMAINS": (bool, True, setting("secure-hsts-include-subdomains")),
    "SECURE_HSTS_PRELOAD": (bool, True, setting("secure-hsts-preload")),
    "SECURE_HSTS_SECONDS": (int, 31536000, setting("secure-hsts-seconds")),
    "SECURE_PROXY_SSL_HEADER": (tuple, ("HTTP_X_FORWARDED_PROTO", "https"), setting("secure-proxy-ssl-header")),
    "SECURE_REFERRER_POLICY": (str, "strict-origin-when-cross-origin", setting("secure-referrer-policy")),
    "SECURE_SSL_REDIRECT": (bool, False, setting("secure-ssl-redirect")),
    "SENTRY_DSN": (str, ""),
    "SENTRY_ENVIRONMENT": (str, ""),
    "SENTRY_SECURITY_TOKEN": (str, ""),
    "SENTRY_SECURITY_TOKEN_HEADER": (str, "X-Sentry-Token"),
    "SESSION_COOKIE_DOMAIN": (str, "", "", True),
    "SESSION_COOKIE_NAME": (str, "aurora_id"),
    "SESSION_COOKIE_SECURE": (bool, True, False, True),
    "SITE_ID": (int, 1),
    "SMART_ADMIN_BOOKMARKS": (parse_bookmarks, ""),
    "STATICFILES_STORAGE": (
        str,
        # "aurora.web.storage.ForgivingManifestStaticFilesStorage",
        "django.contrib.staticfiles.storage.StaticFilesStorage",
    ),
    "STATIC_ROOT": (str, f"{tempfile.gettempdir()}/static/"),
    "STATIC_URL": (str, "static/"),
    "TRANSLATOR_SERVICE": (str, ""),
    "USE_HTTPS": (bool, False),
    "USE_X_FORWARDED_HOST": (bool, "false"),
}

env = SmartEnv(**OPTIONS)
