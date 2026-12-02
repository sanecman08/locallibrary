from datetime import date  # Для свойства is_overdue (часть 8)
import uuid  # Для уникальных идентификаторов экземпляров книг

from django.db import models
from django.urls import reverse  # Для генерации URL по имени маршрута
from django.contrib.auth.models import User  # Часть 8: связь с пользователями


class Genre(models.Model):
    """
    Модель жанра книги (например, Science Fiction, Non Fiction).
    """
    name = models.CharField(max_length=200, help_text='Enter a book genre (e.g. Science Fiction, French Poetry etc.)')

    def __str__(self):
        """Строковое представление объекта модели (в админке и т. п.)."""
        return self.name


class Book(models.Model):
    """
    Модель книги (но не конкретного экземпляра книги).
    """
    title = models.CharField(max_length=200)
    author = models.ForeignKey('Author', on_delete=models.SET_NULL, null=True)
    # ForeignKey: у книги только один автор, у автора много книг.
    # Автор указан строкой, потому что он объявлен ниже в этом файле.
    summary = models.TextField(max_length=1000, help_text='Enter a brief description of the book')
    isbn = models.CharField('ISBN', max_length=13, help_text='13 Character <a href="https://www.isbn-international.org/content/what-isbn">ISBN number</a>')
    genre = models.ManyToManyField(Genre, help_text='Select a genre for this book')
    # ManyToManyField: жанр может содержать много книг, книга может иметь много жанров.
    language = models.ForeignKey(
        'Language',
        on_delete=models.SET_NULL,
        null=True,
        help_text='Select the language this book is written in',
    )  # Решение "Языковая модель - вызов" из части 3

    def __str__(self):
        """Строковое представление объекта модели."""
        return self.title

    def get_absolute_url(self):
        """Возвращает URL для доступа к конкретной книге."""
        return reverse('book-detail', args=[str(self.id)])

    def display_genre(self):
        """Создаёт строку для жанров (используется в admin.py)."""
        return ', '.join(genre.name for genre in self.genre.all()[:3])

    display_genre.short_description = 'Genre'


class BookInstance(models.Model):
    """
    Модель конкретного экземпляра книги (который можно взять в библиотеке).
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, help_text='Unique ID for this particular book across whole library')
    book = models.ForeignKey('Book', on_delete=models.SET_NULL, null=True)
    imprint = models.CharField(max_length=200)
    due_back = models.DateField(null=True, blank=True)
    # Часть 8: кто взял книгу (ForeignKey один-ко-многим: пользователь — много экземпляров)
    borrower = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    LOAN_STATUS = (
        ('m', 'Maintenance'),
        ('o', 'On loan'),
        ('a', 'Available'),
        ('r', 'Reserved'),
    )

    status = models.CharField(
        max_length=1,
        choices=LOAN_STATUS,
        blank=True,
        default='m',
        help_text='Book availability',
    )

    class Meta:
        ordering = ['due_back']
        # Часть 8: собственное право доступа для библиотекарей
        permissions = (("can_mark_returned", "Set book as returned"),)

    @property
    def is_overdue(self):
        """Определяет, просрочена ли книга (пустая due_back не сравнивается)."""
        if self.due_back and date.today() > self.due_back:
            return True
        return False

    def __str__(self):
        """Строковое представление объекта модели."""
        return '{0} ({1})'.format(self.id, self.book.title)


class Author(models.Model):
    """
    Модель автора.
    """
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    date_of_death = models.DateField('Died', null=True, blank=True)

    def get_absolute_url(self):
        """Возвращает URL для доступа к конкретному автору."""
        return reverse('author-detail', args=[str(self.id)])

    def __str__(self):
        """Строковое представление объекта модели."""
        return '{0}, {1}'.format(self.last_name, self.first_name)

    class Meta:
        # Сортировка авторов по фамилии — устраняет UnorderedObjectListWarning
        # при постраничном выводе (часть 6)
        ordering = ['last_name']


class Language(models.Model):
    """
    Модель языка, на котором написана книга (решение вызова из части 3).
    """
    name = models.CharField(max_length=200, help_text="Enter the book's natural language (e.g. English, French, Japanese)")

    def __str__(self):
        """Строковое представление объекта модели."""
        return self.name
