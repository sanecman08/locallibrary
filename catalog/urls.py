from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('books/', views.BookListView.as_view(), name='books'),
    path('book/<int:pk>', views.BookDetailView.as_view(), name='book-detail'),
    # Часть 6, задание "Проверьте себя": страницы авторов
    path('authors/', views.AuthorListView.as_view(), name='authors'),
    path('author/<int:pk>', views.AuthorDetailView.as_view(), name='author-detail'),
    # Часть 8: книги текущего пользователя
    path('mybooks/', views.LoanedBooksByUserListView.as_view(), name='my-borrowed'),
    # Часть 8, "Испытайте себя": все заёмные книги (только библиотекари)
    path('borrowed/', views.LoanedBooksAllListView.as_view(), name='all-borrowed'),
]
