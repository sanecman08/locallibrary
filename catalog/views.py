from django.shortcuts import render

from .models import Book, Author, BookInstance, Genre

from django.views import generic

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin


def index(request):
    """Функция отображения для домашней страницы сайта."""
    # Генерация "количеств" некоторых главных объектов
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()
    # Доступные книги (статус = 'a')
    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()  # Метод 'all()' применён по умолчанию

    # Проверьте себя (часть 5): жанры и книги со словом 'the' в заголовке
    num_genres = Genre.objects.count()
    num_books_containing_the = Book.objects.filter(title__icontains='the').count()

    # Сессии (часть 7): число визитов домашней страницы текущим браузером
    num_visits = request.session.get('num_visits', 0)
    request.session['num_visits'] = num_visits + 1

    # Отрисовка HTML-шаблона index.html с данными внутри переменной context
    return render(
        request,
        'index.html',
        context={
            'num_books': num_books,
            'num_instances': num_instances,
            'num_instances_available': num_instances_available,
            'num_authors': num_authors,
            'num_genres': num_genres,
            'num_books_containing_the': num_books_containing_the,
            'num_visits': num_visits,
        },
    )


# --- Часть 6: обобщённые отображения списков и детальной информации ---

class BookListView(generic.ListView):
    model = Book
    paginate_by = 10


class BookDetailView(generic.DetailView):
    model = Book


class AuthorListView(generic.ListView):
    model = Author
    paginate_by = 10


class AuthorDetailView(generic.DetailView):
    model = Author


# --- Часть 8: заёмные книги ---

class LoanedBooksByUserListView(LoginRequiredMixin, generic.ListView):
    """
    Обобщённый класс-отображение: книги, взятые текущим пользователем.
    """
    model = BookInstance
    template_name = 'catalog/bookinstance_list_borrowed_user.html'
    paginate_by = 10

    def get_queryset(self):
        # 'o' — сохранённый код статуса "on loan";
        # сортировка по due_back: сначала самые старые
        return BookInstance.objects.filter(borrower=self.request.user).filter(status__exact='o').order_by('due_back')


class LoanedBooksAllListView(PermissionRequiredMixin, generic.ListView):
    """
    Испытайте себя (часть 8): все заёмные книги, доступно только
    пользователям с правом catalog.can_mark_returned (библиотекарям).
    Суперпользователю право не нужно — проверки разрешений для него всегда истинны.
    """
    model = BookInstance
    permission_required = 'catalog.can_mark_returned'
    template_name = 'catalog/bookinstance_list_borrowed_all.html'
    paginate_by = 10

    def get_queryset(self):
        return BookInstance.objects.filter(status__exact='o').order_by('due_back')
