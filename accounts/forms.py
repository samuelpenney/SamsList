from django import forms
from django.contrib.auth.forms import (
    AdminUserCreationForm,
    UserChangeForm,
    UserCreationForm,
)

from .models import CustomUser


# Used by the public sign-up page
class CustomUserCreationForm(UserCreationForm):
    # the model allows blank names (AbstractUser default); require them at sign-up
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)

    class Meta:
        model = CustomUser
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
            "zip",
            "phone",
        )


# Used by the admin "Add user" page (Django 5.1+ needs AdminUserCreationForm)
class CustomAdminUserCreationForm(AdminUserCreationForm):
    class Meta:
        model = CustomUser
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
            "zip",
            "phone",
        )


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = (
            "first_name",
            "last_name",
            "username",
            "email",
            "zip",
            "phone",
        )
