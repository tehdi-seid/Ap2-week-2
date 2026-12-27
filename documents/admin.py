from django.contrib import admin
from . import models


@admin.register(models.Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at")
    search_fields = ("name", "description")
    ordering = ("name",)


@admin.register(models.Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "author",
        "category",
        "is_published",
        "views",
        "created_at",
    )

    list_filter = (
        "category",
        "tag",
        "is_published",
        "created_at",
    )

    search_fields = (
        "title",
        "slug",
        "body",
        "author__username",
        "category__name",
        "tag__name",
    )

    ordering = ("-created_at",)

    filter_horizontal = ("tag",)