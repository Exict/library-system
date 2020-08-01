from django.shortcuts import render

# Create your views here.
def library(request):
    return render(request, 'home.html', {})

def login(request):
    return render(request, 'login.html', {})
