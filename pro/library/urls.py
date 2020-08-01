from django.urls import path
from library import views

urlpatterns = [
    path('', views.library, name='library'),
    path('login.html', views.login, name='login'),
]