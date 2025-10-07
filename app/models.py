from django.db import models

class User(models.Model):
    full_name = models.CharField(max_length=150)
    image = models.ImageField()
    phone_number = models.CharField(max_length=14, null=True, blank=True)

class Author(models.Model):
    full_name = models.CharField(max_length=150)
    bio = models.TextField()
    image = models.ImageField()

class Category(models.Model):
    title = models.CharField(max_length=100, unique=True)

  
class Book(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(null=True, blank=True)
    overview = models.TextField(null=True, blank=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='books')
    book_file = models.FileField()


class Comment(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    rating = models.IntegerField(default=0)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)