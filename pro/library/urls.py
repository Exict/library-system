from django.urls import path
from library import views

urlpatterns = [
    path('login.html', views.login, name='login'),
    path('', views.library, name='library'),
    
  
]