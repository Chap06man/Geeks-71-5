from django.shortcuts import render,get_object_or_404
from django.http.response import HttpResponse
from django.utils import timezone
from book.models import Book

def about_me_view(request):
    if request.method == 'GET':
        return HttpResponse('Меня зовут Сардар и мне 19 лет')

def favorite_writer_view(request):
    if request.method == 'GET':
        return HttpResponse('Мой самый любымий писатель Jack London')

def date_time_view(request):
    d = timezone.localtime()
    d2 = d.strftime("%d.%m.%Y. %H:%M:%S")
    if request.method == 'GET':
        return HttpResponse(f'{d2} - Текуща дата и время')

def book_list_view(request):
    if request.method == 'GET':
        book = Book.objects.all().order_by('-id')
    return render(request, 'book_list.html', {'book_list': book})

def book_detail_view(request, id):
    if request.method == 'GET':
        book_id = get_object_or_404(Book, id=id)
    return render(request, 'book_detail.html', {'book_id': book_id})