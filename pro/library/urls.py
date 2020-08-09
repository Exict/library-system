from django.urls import path
from django.conf.urls import url
from library import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home.html', views.library, name='library'),
    path('addbook.html', views.createBook, name='createBook'),
    path('Edit/<int:id>', views.editBook, name='editBook'),
    path('Update/<int:id>', views.updateBook, name='updateBook'),
    path('Delete/<int:id>', views.deleteBook, name='deleteBook'),


] 