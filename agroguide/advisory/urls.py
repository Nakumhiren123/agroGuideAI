from django.urls import path
from . import views

urlpatterns = [

    path('', views.login_view, name='login'),

    path('register/', views.register_view, name='register'),

    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('ask/', views.ask_question, name='ask'),
    path('upload/', views.upload_image, name='upload'),
    

]