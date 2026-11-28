from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=CustomUser.Role.choices,
        initial=CustomUser.Role.BUYER,
        label="Rol",
        widget=forms.Select(attrs={"class": "form-control"}),
    )
    phone = forms.CharField(
        max_length=20,
        required=False,
        label="Telefon raqam",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "+998..."}),
    )

    class Meta:
        model = CustomUser
        fields = ("username", "email", "phone", "role", "password1", "password2")
        labels = {
            "username": "Foydalanuvchi nomi",
            "email": "Email",
        }
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }
