from django.urls import path
from . import views  

urlpatterns = [
    path("post1", views.post1, name="post1"),   # Add your view function here,
    path("post2", views.post2, name="post2"), # Add your view function here,
    path("post3", views.post3, name="post3"), # Add your view function here,
    path("add/", views.add_recipe, name="add_recipe"), # Add your view function here,
]