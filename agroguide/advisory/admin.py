from django.contrib import admin
from .models import Farmer, Question, AIResponse

# Register your models here.
admin.site.register(Farmer)
admin.site.register(Question)
admin.site.register(AIResponse)