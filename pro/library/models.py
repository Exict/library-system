from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=150, unique = True)
    genre = models.CharField(max_length=50)
    author = models.CharField(max_length=150)
    quantity = models.IntegerField(default=0)
    status = models.CharField(max_length=50)
    class Meta:
        db_table = "books"

#class User(models.Model):
   # user_name
    #user_mobile
   # gender
   # joined_date