from django.shortcuts import render
from django.http.response import HttpResponse
from django.utils import timezone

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