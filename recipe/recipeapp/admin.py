from django.contrib import admin
from .models import Recipe

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("title", "cooking_time", "created_at")
    list_display_links = ("title",)
    search_fields = ("title", "ingredients")
    list_filter = ("created_at", "cooking_time")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)