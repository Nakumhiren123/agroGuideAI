from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class Farmer(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username


class Question(models.Model):

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)

    crop = models.CharField(max_length=100)

    question = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.crop


class AIResponse(models.Model):

    question = models.OneToOneField(Question, on_delete=models.CASCADE)

    response = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class CropImage(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    crop_name = models.CharField(max_length=100)

    image = models.ImageField(upload_to="crop_images/")

    result = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.crop_name