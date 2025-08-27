from django.shortcuts import render

from django.http import HttpRequest, HttpResponse
from .models import Books, Genre
# Create your views here.

def home(request: HttpRequest):
    books = Books.objects.all()
    genres = Genre.objects.all()
    featured_books = Books.objects.all()[:3]

    context = {
        'books': books,
        'genres': genres,
        'featured_books': featured_books
    }

    return render(request, 'bookstore/index.html', context)


def books_by_genre(request: HttpRequest, genre_id: int):
    books = Books.objects.filter(genre_id=genre_id)
    genres = Genre.objects.all()

    context = {
        'books': books,
        'genres': genres
    }

    return render(request, 'bookstore/index.html', context)



def show_in_detail(request: HttpRequest, pk: int):
    genres = Genre.objects.all()
    book = Books.objects.get(pk=pk)
    context = {
        'book': book,
        'genres': genres
    }
    return render(request, 'bookstore/detail.html', context)

