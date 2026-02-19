import os
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

from .forms import RegisterForm, LoginForm, QuestionForm, CropImageForm

from .models import Farmer, Question, AIResponse, CropImage

from .ai import get_ai_advice
from ml.predict import predict_disease
from ml.treatment import get_treatment
# Create your views here.
def register_view(request):

    form = RegisterForm()

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(

                username=form.cleaned_data['username'],

                email=form.cleaned_data['email'],

                password=form.cleaned_data['password']

            )

            Farmer.objects.create(

                user=user,

                phone=form.cleaned_data['phone'],

                location=form.cleaned_data['location']

            )

            return redirect('login')

    return render(request, 'advisory/register.html', {'form': form})


def login_view(request):

    form = LoginForm()

    if request.method == "POST":

        form = LoginForm(request.POST)

        if form.is_valid():

            user = authenticate(

                username=form.cleaned_data['username'],

                password=form.cleaned_data['password']

            )

            if user:

                login(request, user)

                return redirect('dashboard')

    return render(request, 'advisory/login.html', {'form': form})


def logout_view(request):

    logout(request)

    return redirect('login')


def dashboard(request):

    return render(request, 'advisory/dashboard.html')


def ask_question(request):

    form = QuestionForm()

    if request.method == "POST":

        form = QuestionForm(request.POST)

        if form.is_valid():

            farmer = Farmer.objects.get(user=request.user)

            question = form.save(commit=False)

            question.farmer = farmer

            question.save()

            response = get_ai_advice(

                question.crop,

                question.question,

                farmer.location

            )

            AIResponse.objects.create(

                question=question,

                response=response

            )

            return render(

                request,

                'advisory/response.html',

                {'response': response}

            )

    return render(request, 'advisory/ask_question.html', {'form': form})


def upload_image(request):

    if request.method == "POST":

        form = CropImageForm(request.POST, request.FILES)

        if form.is_valid():

            obj = form.save(commit=False)

            obj.user = request.user

            obj.save()

            # Get image path
            image_path = obj.image.path

            # Predict disease
            disease = predict_disease(image_path)

            disease = disease.replace("___", " ").replace("_", " ")

            # Get treatment suggestion
            treatment = get_treatment(disease)

            # Save result
            obj.result = disease
            obj.save()

            return render(request, "advisory/result.html", {
                "disease": disease,
                "treatment": treatment,
                "image": obj.image.url})

    else:

        form = CropImageForm()

    return render(request, "advisory/upload.html", {"form": form})