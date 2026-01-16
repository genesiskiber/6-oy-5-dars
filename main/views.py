from django.shortcuts import render
from .models import Genre, Book


def index(request):
    genres = Genre.objects.all()
    books = Book.objects.select_related('genre').all()

    context = {
        'genres': genres,
        'books': books
    }
    return render(request, 'index.html', context)
