from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from .models import Book
from .models import User
from .models import Borrow
from .models import Reserve
from .forms import BookForm
from .forms import UserForm
from .forms import BorrowForm
from .forms import ReserveForm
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
        users=User.objects.all()
        borrows=Borrow.objects.all()
        reserves=Reserve.objects.all()
        return render(request,'home.html',{"data":showall,"users": users, "borrows": borrows, "reserves": reserves})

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

def createUser(request):
        if request.method == 'POST':
                if request.POST.get('user_name') and request.POST.get('user_mobile') and request.POST.get('gender') and request.POST.get('joined_date') and request.POST.get('current_borrows') and request.POST.get('current_reserves'):
                        saveuser = User()
                        saveuser.user_name=request.POST.get('user_name')
                        saveuser.user_mobile=request.POST.get('user_mobile')
                        saveuser.gender=request.POST.get('gender')
                        saveuser.joined_date=request.POST.get('joined_date')
                        saveuser.current_borrows=request.POST.get('current_borrows')
                        saveuser.current_reserves=request.POST.get('current_reserves')
                        saveuser.save()
                        messages.success(request, 'user'+ saveuser.user_name+'is saved')
                return render(request,'adduser.html')
        else:
                return render(request, 'adduser.html')
                
def deleteUser(request, id):
        deleteuser=User.objects.get(id=id)
        deleteuser.delete()
        showdata=User.objects.all()
        return render (request, "home.html", {"users":showdata})

def editUser(request,id):
        editobj=User.objects.get(id=id)
        return render(request,'editUser.html',{"User":editobj})

def updateUser(request,id):
        Updateuser= User.objects.get(id=id)
        form=UserForm(request.POST, instance= Updateuser)
        if form.is_valid():
                form.save()
                messages.success(request, 'record updated')
                return render(request,'editUser.html',{"User":Updateuser})

def issueBook(request):
        if request.method == 'POST':
                if request.POST.get('user_name') and request.POST.get('title') and request.POST.get('genre') and request.POST.get('author') and request.POST.get('quantity'):
                        saveborrow = Borrow()
                        saveborrow.user_name=request.POST.get('user_name')
                        saveborrow.title=request.POST.get('title')
                        saveborrow.genre=request.POST.get('genre')
                        saveborrow.author=request.POST.get('author')
                        saveborrow.quantity=request.POST.get('quantity')
                        saveborrow.save()
                        messages.success(request, 'user'+ saveborrow.user_name+'is saved')
                return render(request,'issuebook.html')
        else:
                return render(request, 'issuebook.html')

def reserveBook(request):
        if request.method == 'POST':
                if request.POST.get('user_name') and request.POST.get('title') and request.POST.get('genre') and request.POST.get('author') and request.POST.get('quantity'):
                        savereserve = Reserve()
                        savereserve.user_name=request.POST.get('user_name')
                        savereserve.title=request.POST.get('title')
                        savereserve.genre=request.POST.get('genre')
                        savereserve.author=request.POST.get('author')
                        savereserve.quantity=request.POST.get('quantity')
                        savereserve.save()
                        messages.success(request, 'user'+ savereserve.user_name+'is saved')
                return render(request,'reservebook.html')
        else:
                return render(request, 'reservebook.html')

def deleteIssue(request, id):
        deleteissue=Borrow.objects.get(id=id)
        deleteissue.delete()
        showdata=Borrow.objects.all()
        return render (request, "home.html", {"showdata":showdata})

def deleteReserve(request, id):
        deletereserve=Reserve.objects.get(id=id)
        deletereserve.delete()
        showdata=Reserve.objects.all()
        return render (request, "home.html", {"showdata":showdata})