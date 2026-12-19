"""dev module."""
from base import *

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = "django-insecure-vo69n3dz))zum*wu6fp#q)=!8f0e!1=up2)h!zh6a4_izz8pbn"

ALLOWED_HOSTS = ["*"]

# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# REST FRAMEWORK
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = (
    "rest_framework.renderers.JSONRenderer",
    "rest_framework.renderers.BrowsableAPIRenderer",
)
REST_FRAMEWORK["TEST_REQUEST_DEFAULT_FORMAT"] = "json"
"""
Por defecto APIClient (que hereda de django.test.Client) serializa un dict como multipart/form-data cuando no le dices
lo contrario.
Pero TokenObtainPairView y TokenRefreshView de SimpleJWT solo tienen JSONParser configurado. AL recivir multipart -> 405
Unsuported Media Type
"""

SIMPLE_JWT["SIGNING_KEY"] = SECRET_KEY

SQLSERVER_CONFIG = {
    "host": "127.0.0.1",
    "port": "1433",
    "zunpr": "ZunPR",
    "user": "app_user",
    "password": "SoloLectura",
}