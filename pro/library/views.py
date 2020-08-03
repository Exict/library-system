from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

def login(request):
    form = UserCreationForm()
    context = {'form': form}
    return render(request, 'login.html', {})
    
def library(request):
    return render(request, 'home.html', {})