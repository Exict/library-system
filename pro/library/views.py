from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from .models import Book
from .forms import BookForm
from django.contrib import messages


# Create your views here.

def login_view(request):
        if request.method == 'POST':
                form = AuthenticationForm(data=request.POST)
                if form.is_valid():
                        user = form.get_user()
                        login(request, user)
                        return redirect('home.html')
        else:
                form = AuthenticationForm()
                return render(request, 'login.html', {'form':form})

def library(request):
        showall=Book.objects.all()
        return render(request,'home.html',{"data":showall})

def createBook(request):
        if request.method == 'POST':
                if request.POST.get('title') and request.POST.get('genre') and request.POST.get('author') and request.POST.get('quantity') and request.POST.get('status'):
                        saverecord = Book()
                        saverecord.title=request.POST.get('title')
                        saverecord.genre=request.POST.get('genre')
                        saverecord.author=request.POST.get('author')
                        saverecord.quantity=request.POST.get('quantity')
                        saverecord.status=request.POST.get('status')
                        saverecord.save()
                        messages.success(request, 'Title'+ saverecord.title+'is saved')
                return render(request,'addbook.html')
        else:
                return render(request, 'addbook.html')
def editBook(request,id):
        editobj=Book.objects.get(id=id)
        return render(request,'Edit.html',{"Book":editobj})

def updateBook(request,id):
        Updatebook= Book.objects.get(id=id)
        form=BookForm(request.POST, instance= Updatebook)
        if form.is_valid():
                form.save()
                messages.success(request, 'record updated')
                return render(request,'Edit.html',{"Book":Updatebook})

def deleteBook(request, id):
        deletebook=Book.objects.get(id=id)
        deletebook.delete()
        showdata=Book.objects.all()
        return render (request, "home.html", {"data":showdata})