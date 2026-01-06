from django.contrib import admin
from .models import Add_movies
# Register your models here.

class Display(admin.ModelAdmin):
    list_display = ["name","language","screens","director","price","time"]
admin.site.register(Add_movies,Display)
