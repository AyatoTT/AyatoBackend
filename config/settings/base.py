import os
from pathlib import Path
import environ
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env()
# Read .env explicitly from project root to avoid CWD issues
environ.Env.read_env(str(BASE_DIR / '.env'))


## Removed legacy SWAGGER_SERVERS block (replaced by SPECTACULAR_SETTINGS servers)

SECRET_KEY = env('DJANGO_SECRET_KEY', default='django-insecure-change-me-please')
DEBUG = env.bool('DJANGO_DEBUG', default=True)
ALLOWED_HOSTS = env.list('DJANGO_ALLOWED_HOSTS', default=['localhost', '127.0.0.1'])

# Database - PostgreSQL with Docker
DATABASES = {
    'default': env.db(
        'DATABASE_URL',
        default='postgresql://postgres:postgres@localhost:5432/auth_project'
    )
}

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # API schema
    'drf_spectacular',

    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',

    'apps.users.apps.UsersConfig',
    'apps.authentication.apps.AuthenticationConfig',
]

# URL dispatcher and application entry points
ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'
ASGI_APPLICATION = 'config.asgi.application'

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

AUTH_USER_MODEL = 'users.User'

# DRF Configuration
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.BasicAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# Build OpenAPI servers list from env
_swagger_servers = env.list('SWAGGER_SERVERS', default=[])
if _swagger_servers:
    _OPENAPI_SERVERS = [{'url': u} for u in _swagger_servers if u]
else:
    _local = env('SWAGGER_LOCAL_BASE_URL', default='http://localhost:8000/')
    _external = env('SWAGGER_EXTERNAL_BASE_URL', default='')
    _OPENAPI_SERVERS = [{'url': _local}]
    if _external:
        _OPENAPI_SERVERS.append({'url': _external})

SPECTACULAR_SETTINGS = {
    'TITLE': 'Auth API',
    'DESCRIPTION': 'Authentication and user profile API',
    'VERSION': '1.0.0',
    'SERVERS': _OPENAPI_SERVERS,
    'COMPONENTS': {
        'securitySchemes': {
            'basicAuth': {
                'type': 'http',
                'scheme': 'basic',
                'description': 'Введите email и пароль для авторизации',
            },
            'bearerAuth': {
                'type': 'http',
                'scheme': 'bearer',
                'bearerFormat': 'JWT',
                'description': 'JWT Bearer токен',
            },
        }
    },
    # По умолчанию используем BasicAuth
    'SECURITY': [{'basicAuth': []}],
}

# JWT Settings
from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}

# CORS
CORS_ALLOWED_ORIGINS = env.list('CORS_ALLOWED_ORIGINS', default=[])

# Остальные настройки...
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
