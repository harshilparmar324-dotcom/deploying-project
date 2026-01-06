from django.db import models

# Create your models here.

class Add_movies(models.Model):
    name=models.CharField(max_length=100)
    language=models.CharField(max_length=1000)
    screens=models.CharField(max_length=1500)
    director=models.CharField(max_length=500)
    price=models.DecimalField(max_digits=999999,decimal_places=2)
    time=models.TimeField()