from django import forms
from .models import Password

class PasswordForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Password
        fields = ["sitio", "username", "password"]  # sin 'usuario'