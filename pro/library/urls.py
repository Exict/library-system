from django.urls import path
from django.conf.urls import url
from library import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home.html', views.library, name='library'),
    path('Books/Add', views.createBook, name='createBook'),
    path('Books/Edit/<int:id>', views.editBook, name='editBook'),
    path('Users/Edit/<int:id>', views.editUser, name='editUser'),
    path('Books/Update/<int:id>', views.updateBook, name='updateBook'),
    path('Users/Update/<int:id>', views.updateUser, name='updateUser'),
    path('Books/Delete/<int:id>', views.deleteBook, name='deleteBook'),
    path('Users/Delete/<int:id>', views.deleteUser, name='deleteUser'),
    path('Issue/Delete/<int:id>', views.deleteIssue, name='deleteIssue'),
    path('Reserve/Delete/<int:id>', views.deleteReserve, name='deleteReserve'),
    path('adduser.html', views.createUser, name='createUser'),
    path('issuebook.html', views.issueBook, name='issueBook'),
    path('reservebook.html', views.reserveBook, name='reserveBook'),

] 