"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from book.views import (
    about_me_view,
    favorite_writer_view,
    date_time_view,
    book_list_view,
    book_detail_view,
    create_book_view,
    delete_book_view,
    update_book_view
)
from cloth.views import thing_list_view
from myShop.views import product_detail,product_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('about_me/', about_me_view),
    path('favorite_writer/', favorite_writer_view),
    path('date_time/', date_time_view),
    path('book_list/', book_list_view),
    path('book_detail/<int:id>/', book_detail_view),
    path('thing_list/', thing_list_view),
    path('product_list/',product_list),
    path('product_detail/<int:id>/',product_detail),

    #lesson4
    path('create_book/',create_book_view),
    path('book_list/<int:id>/delete/', delete_book_view),
    path('book_list/<int:id>/update/', update_book_view)]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
