from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomAdminUserCreationForm, CustomUserChangeForm
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    add_form = CustomAdminUserCreationForm
    form = CustomUserChangeForm
    model = CustomUser
    list_display = [
        "email",
        "username",
        "first_name",
        "last_name",
        "zip",
        "phone",
        "is_staff",
    ]
    fieldsets = UserAdmin.fieldsets + ((None, {"fields": ("zip", "phone")}),)
    add_fieldsets = UserAdmin.add_fieldsets + ((None, {"fields": ("first_name", "last_name", "email", "zip", "phone")}),)


admin.site.register(CustomUser, CustomUserAdmin)
