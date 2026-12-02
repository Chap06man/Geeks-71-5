from django.contrib import admin
from . models import Thing,Person,Barcode,CommentThing

admin.site.register(Thing)
admin.site.register(CommentThing)
admin.site.register(Barcode)
admin.site.register(Person)