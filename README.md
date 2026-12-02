# LocalLibrary — сайт местной библиотеки (учебный проект MDN)

Собран по руководству MDN «Веб-фреймворк Django (Python)», части 2–8.

Что реализовано:
- Скелет проекта и приложение catalog (часть 2)
- Модели Author, Book, BookInstance, Genre, Language (часть 3 + решение вызова)
- Регистрация моделей в админке (часть 4)
- Домашняя страница с счётчиками и счётчиком визитов через сессии (части 5 и 7)
- Списки и детальные страницы книг и авторов с пагинацией (часть 6)
- Аутентификация: вход, выход, сброс пароля; книги, взятые пользователем;
  список всех заёмных книг для библиотекарей (часть 8)

## Запуск (Windows; на macOS/Linux замените py -3 на python3)

    py -3 -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    py -3 manage.py makemigrations
    py -3 manage.py migrate
    py -3 manage.py createsuperuser
    py -3 manage.py runserver

Открыть http://127.0.0.1:8000/

Полезные адреса:
- /catalog/ — домашняя страница
- /catalog/books/ и /catalog/authors/ — списки
- /catalog/mybooks/ — книги текущего пользователя (нужен вход)
- /catalog/borrowed/ — все заёмные книги (нужно право can_mark_returned)
- /admin/ — админ-панель
- /accounts/login/, /accounts/logout/ — вход и выход

Примечания:
- SECRET_KEY в settings.py — заглушка CHANGE_ME, смените перед деплоем.
- В статье часть 6 использовала django.conf.urls.url(); он удалён с Django 4.0,
  маршруты записаны современным эквивалентом path().
- Сброс пароля пишет письма в консоль (EMAIL_BACKEND console) — ссылку для сброса
  можно скопировать из терминала отладочного сервера.
