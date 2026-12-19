"""prod module."""
from base import *

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env("SECRET_KEY")


ALLOWED_HOSTS = env.list("ALLOWED_HOSTS")

# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.engine.postgresql",
        "NAME": env("DB_NAME"),
        "USER": env("DB_USER"),
        "PASSWORD": env("DB_PASSWORD"),
        "HOST": env("DB_HOST"),
        "PORT": env("DB_PORT"),
    }
}

REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = (
    "rest_framework.renderers.JSONRenderer",
)


SIMPLE_JWT["SIGNING_KEY"] = SECRET_KEY

SQLSERVER_CONFIG = {
    "host": env("SQLSERVER_HOST"),
    "port": env("SQLSERVER_PORT"),
    "zunpr": env("SQLSERVER_ZUNPR"),
    "user": env("SQLSERVER_USER"),
    "password": env("SQLSERVER_PASSWORD")
}

#===============================================================#
# LDAP / ACTIVE DIRECTORY
#===============================================================#
LDAP_CONFIG = {
    "enabled": env.bool("LDAP_ENABLED"),
    "server": env("LDAP_SERVER"),
    "port": env.int("LDAP_PORT"),
    "use_ssl": env.bool("LDAP_USE_SSL"),
    "connect_timeout": env.int("LDAP_CONNECT_TIMEOUT"),
    "bind_user": env("LDAP_BIND_USER"),
    "bind_password": env("LDAP_BIND_PASSWORD"),
    "search_base": env("LDAP_SEARCH_BASE"),
    "domain": env("LDAP_DOMAIN"),
}

AUTHENTICATION_BACKENDS = [
    "apps.users.ldap_backend.LDAPBackend",
    "django.contrib.auth.backends.ModelBackend"
]

#===============================================================#
# CORS
#===============================================================#
CORS_ALLOWED_ORIGINS = env.list("CORS_ALLOWED_ORIGINS")

CORS_ALLOWED_HEADERS = [
    "accept",
    "authorization",
    "content-type",
    "origin",
    "user-agent",
    "x-csrftoken",
    "x-requested-with",
]

CORS_ALLOW_METHODS = [
    "DELETE",
    "GET",
    "OPTIONS",
    "PATCH",
    "POST",
    "PUT"
]