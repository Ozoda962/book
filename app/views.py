from django.shortcuts import render, HttpResponse
from .models import Book, Category, Comment
from rest_framework.decorators import api_view
from rest_framework.response import Response

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book

@api_view()
def book_list(request):
    books = Book.objects.all()
    data = []
    for b in books:
        data.append({
            'id': b.id,
            'title': b.title,
            'author': b.author.name,
            'category': b.category.name,
            'description': b.description,
        })
    return Response(data)


@api_view()
def book_detail(request, pk):
    try:
        book = Book.objects.get(id=pk)
        data = {
            'id': book.id,
            'title': book.title,
            'author': book.author.name,
            'category': book.category.name,
            'description': book.description,
        }
        return Response(data)
    except:
        return Response({"msg": "Kitob topilmadi"}, status=400)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Book

@api_view()
def book_search(request):
    search = request.query_params.get('search')
    books = Book.objects.all()
    if search:
        books = books.filter(title__icontains=search)
    data = [
        {'id': b.id, 'title': b.title, 'author': b.author.name, 'category': b.category.name}
        for b in books
    ]
    return Response(data)

