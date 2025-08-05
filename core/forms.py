from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'user_type', 'profile_photo',)
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'ইউজারনেম'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'প্রথম নাম'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'শেষ নাম'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ইমেইল'}),
            'user_type': forms.Select(attrs={'class': 'block w-full'}),
        }


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'user_type',
            'profile_photo',
        )
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'ইউজারনেম'}),
            'first_name': forms.TextInput(attrs={'placeholder': 'প্রথম নাম'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'শেষ নাম'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ইমেইল'}),
            'user_type': forms.Select(attrs={'class': 'block w-full'}),
        }

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'placeholder': 'ইউজারনেম'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'পাসওয়ার্ড'}))

