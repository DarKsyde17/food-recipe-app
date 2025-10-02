from django import forms
from . import models

class RecipeForm(forms.ModelForm):
    class Meta:
        model = models.Recipe
        fields = ['banner', 'title', 'description', 'ingredients', 'instructions', 'cooking_time', 'slug']