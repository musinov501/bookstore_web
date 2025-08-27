from collections import namedtuple

from django.urls import path
from .views import home, books_by_genre, show_in_detail

urlpatterns = [
    path('', home, name='home'),
    path('genre/<int:genre_id>/', books_by_genre, name="by_genre"),
    path('books/<int:pk>/',show_in_detail, name = 'detail')

]