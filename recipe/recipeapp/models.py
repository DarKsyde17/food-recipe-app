from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Recipe(models.Model):
    banner = models.ImageField(default = "fallback.png", blank = True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()
    cooking_time = models.IntegerField(help_text="Time in minutes")
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, default = None)

    def __str__(self):
        return self.title
