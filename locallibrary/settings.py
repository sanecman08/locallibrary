"""
Django settings for locallibrary project.

Skeleton generated via django-admin, extended per MDN tutorial parts 2-8.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# WARNING: CHANGE_ME before deployment!
SECRET_KEY = 'django-insecure-CHANGE_ME_before_deploy'

# WARNING: set to False before deployment!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',           # Фреймворк аутентификации и моделей по умолчанию (часть 8)
    'django.contrib.contenttypes',   # Даёт разрешения, связанные с моделями (часть 8)
    'django.contrib.sessions',       # Сессии (часть 7)
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'catalog.apps.CatalogConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',   # Управление сессиями между запросами
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Связывает пользователей, использующих сессии, с запросами
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'locallibrary.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Каталог templates уровня проекта — для шаблонов аутентификации (часть 8)
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'locallibrary.wsgi.application'


# Database (SQLite — настроена по умолчанию, часть 2)

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# Internationalization

LANGUAGE_CODE = 'ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Часть 8: аутентификация ---

# Перенаправление на главную после входа (по умолчанию /accounts/profile/)
LOGIN_REDIRECT_URL = '/'

# Куда отправлять неавторизованных при обращении к закрытым страницам
LOGIN_URL = '/accounts/login/'

# Письма сброса пароля выводятся в консоль (для тестирования без SMTP)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
