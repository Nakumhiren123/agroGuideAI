from django import forms
from django.contrib.auth.models import User
from .models import Question, CropImage


class RegisterForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput)

    phone = forms.CharField(max_length=15)

    location = forms.CharField(max_length=100)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']


class LoginForm(forms.Form):

    username = forms.CharField()

    password = forms.CharField(widget=forms.PasswordInput)


class QuestionForm(forms.ModelForm):

    class Meta:

        model = Question

        fields = ['crop', 'question']

class CropImageForm(forms.ModelForm):

    class Meta:

        model = CropImage

        fields = ["crop_name", "image"]