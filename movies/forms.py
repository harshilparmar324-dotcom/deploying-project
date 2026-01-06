from django import forms
from . import models
class Movies_forms(forms.ModelForm):
    class Meta:
        model=models.Add_movies
        fields="__all__"