from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from core.models import CustomUser

# Sign Up Form
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2')

# Sign In Form
class SignInForm(AuthenticationForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
