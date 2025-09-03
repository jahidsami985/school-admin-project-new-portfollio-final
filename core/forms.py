# core/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser, Student


class SignUpForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'password1', 'password2', 'email']


class SignInForm(AuthenticationForm):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)


# ✅ Correct StudentForm
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['user', 'roll', 'department', 'phone']
