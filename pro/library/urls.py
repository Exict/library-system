from django.urls import path
from library import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('home.html', views.library, name='library'),
    
  
]