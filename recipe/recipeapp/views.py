from django.shortcuts import render, redirect
from .forms import RecipeForm
# Add your function-based views here.
def post1(request):
    return render(request, "recipeapp/jollof_rice.html")

def post2(request):
    return render(request, "recipeapp/pasta.html")

def post3(request):
    return render(request, "recipeapp/garlic_shrimp.html")


def add_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            newpost = form.save(commit = False)
            newpost.author = request.user
            newpost.save()
            return redirect("home") # Redirect to a success page or home page
    else:
        form = RecipeForm()

    return render(request, "recipeapp/recipe_form.html", {"form": form})