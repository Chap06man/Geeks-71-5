from django.shortcuts import render
from cloth.models import Thing
from django.db.models import Avg

def thing_list_view(request):
    if request.method == 'GET':
        thing = Thing.objects.annotate(
            avg_mark = Avg('reviews__mark')
        )
    return render(request, 'thing_list.html', {'thing': thing})
