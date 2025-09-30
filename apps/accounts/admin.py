from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile

# extends Django’s default UserAdmin,
# so you keep all standard functionality (password management, permissions, etc.).
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "role", "is_staff", "is_superuser")
    list_filter = ("role", "is_staff", "is_superuser")
    search_fields = ("email", "username")
    ordering = ("email",)

    # show role in edit form
    fieldsets = UserAdmin.fieldsets + (
        ("Role", {"fields": ("role",)}),
    )

    # show role and email in add user form
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Custom Fields", {"fields": ("role", "email")}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "bio","avatar")


