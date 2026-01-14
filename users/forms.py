from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class UserRegisterForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=150, 
        required=True,
        widget=forms.TextInput(attrs={'placeholder': 'First Name'})
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget= forms.TextInput(attrs = {
            'placeholder' : 'Last Name'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={'placeholder': 'Email'})
    )
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
    )

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    # class userLoginForm(AuthenticationForm):
        # username = forms.CharField(
        #     widget = forms.TextInput( attrs = {'placeholder': 'Username'})
        # )
        # password = forms.CharField(
        #     widget = forms.PasswordInput(attrs ={'placeholder' :'Password'})
        # )
class UserLoginForm(AuthenticationForm):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)

                self.fields['username'].widget.attrs.update({
            'placeholder': 'Username'
        })
                self.fields['password'].widget.attrs.update({
            'placeholder': 'Password'
        })

