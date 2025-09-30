from django.contrib import admin
from .models import Category, Course

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}  # يعبي السلاج تلقائياً من الاسم
    ordering = ("name",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "level", "created_by", "created_at")
    list_filter = ("level", "category")
    search_fields = ("title", "description", "category__name", "created_by__username")
    ordering = ("-created_at",)

    fieldsets = (
        (None, {
            "fields": ("title", "description", "category", "level", "created_by")
        }),
    )
