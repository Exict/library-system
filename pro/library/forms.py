from django import forms
from .models import Book
from .models import User
from .models import Borrow
from .models import Reserve

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields  = '__all__'

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields  = '__all__'

class BorrowForm(forms.ModelForm):
    class Meta:
        model = Borrow
        fields  = '__all__'
class ReserveForm(forms.ModelForm):
    class Meta:
        model = Reserve
        fields  = '__all__'


