from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    pass


class ProfileForm(forms.Form):
    age = forms.IntegerField()
    dob = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    contact = forms.CharField(max_length=15)
    address = forms.CharField(
        widget=forms.Textarea
    )