from django.db import models 

class Book(models.Model):
    title = models.CharField(max_length=150, unique = True)
    genre = models.CharField(max_length=50)
    author = models.CharField(max_length=150)
    quantity = models.IntegerField(default=0)
    status = models.CharField(max_length=50)
    class Meta:
        db_table = "books"

class User(models.Model):
    user_name = models.CharField(max_length=150, unique = True)
    user_mobile = models.IntegerField(default=0)
    gender = models.CharField(max_length=50)
    joined_date = models.DateField()
    current_borrows = models.IntegerField(default=0)
    current_reserves = models.IntegerField(default=0)
    class Meta:
        db_table = "users"

class Borrow(models.Model):
    user_name = models.CharField(max_length=150, unique = True)
    title = models.CharField(max_length=150, unique = True)
    genre = models.CharField(max_length=50)
    author = models.CharField(max_length=150)
    quantity = models.IntegerField(default=0)
    class Meta:
        db_table = "borrows"

class Reserve(models.Model):
    user_name = models.CharField(max_length=150, unique = True)
    title = models.CharField(max_length=150, unique = True)
    genre = models.CharField(max_length=50)
    author = models.CharField(max_length=150)
    quantity = models.IntegerField(default=0)
    class Meta:
        db_table = "reserves"
        


