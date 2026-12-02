from django.shortcuts import render,get_object_or_404,redirect
from django.http.response import HttpResponse
from django.utils import timezone
from book.models import Book
from book.forms import BookForm

#create
def create_book_view(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/book_list/')
    else:
        form = BookForm()

    return render(request, 'create_book.html', {'form': form})

#update
def update_book_view(request, id):
    book_id = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book_id)
        if form.is_valid():
            form.save()
            return redirect('/book_list/')
    else:
        form = BookForm(instance=book_id)
    return render(request, 'update_book.html', {'form': form, 'book_id': book_id})

#delete
def delete_book_view(request, id):
    book_id = get_object_or_404(Book,id=id)
    book_id.delete()
    return redirect('/book_list/')



#----------------------------------------------------------------------------------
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