from django.shortcuts import render
from . forms import Movies_forms
from . models import Add_movies
# Create your views here.

def home(request):
    return render(request,'html/home.html')

def add_movies(request):
    if request.method == "POST":
        movie=Movies_forms(request.POST)
        if movie.is_valid():
            movie.save(commit=True)
    movie=Movies_forms()
    return render(request,'html/movie_form.html',{"movies":movie})

def display_movies(request):
    dis=Add_movies.objects.all()
    return render(request,'html/available_movies.html',{"data":dis})