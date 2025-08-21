# from tkinter.constants import CASCADE

from django.db import models
from django.db.models import CharField, TextField, CASCADE, URLField


# Create your models here.


class Genre(models.Model):
    name = CharField(max_length=150)


    def __str__(self):
        return self.name



class Books(models.Model):
    title = models.CharField(max_length=150)
    author = models.CharField(max_length=155)
    date_of_release = CharField(max_length=200)
    description = TextField(help_text="Write a bit about the book")
    cover_url = URLField(blank=True, null=True)
    genre = models.ForeignKey(Genre, on_delete=CASCADE)


    def __str__(self):
        return self.title