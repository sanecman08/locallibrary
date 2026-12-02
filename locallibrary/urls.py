"""locallibrary URL Configuration

The `urlpatterns` list routes URLs to views.
"""
from django.urls import include, path
from django.contrib import admin
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
]

# Используйте include() чтобы добавлять URL из каталога приложения
urlpatterns += [
    path('catalog/', include('catalog.urls')),
]

# Перенаправление запросов с корневого URL на URL приложения
urlpatterns += [
    path('', RedirectView.as_view(url='/catalog/', permanent=True)),
]

# Размещение статических файлов на период разработки
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Часть 8: встроенные URL аутентификации (login, logout, управление паролем)
urlpatterns += [
    path('accounts/', include('django.contrib.auth.urls')),
]
