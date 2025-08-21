
from django.urls import path
from .views import home, books_by_genre, about

urlpatterns = [
    path('', home, name='home'),
    path('genre/<int:genre_id>/', books_by_genre, name="by_genre"),
    path('about/', about, name="about")
]