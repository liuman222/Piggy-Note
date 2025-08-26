from django.contrib import admin
from .models import Category, Item


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "updated_at")
    search_fields = ("name", "slug", "description")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("name",)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_published", "published_at", "updated_at")
    list_filter = ("is_published", "category")
    search_fields = ("title", "slug", "content")
    prepopulated_fields = {"slug": ("title",)}
    autocomplete_fields = ("category", "author")
    date_hierarchy = "published_at"
    ordering = ("-published_at",)
