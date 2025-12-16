from django.urls import path
from . import views

urlpatterns = [
    path('', views.health_check, name='root'),
    path('health', views.health_check, name='health'),
    path('register', views.register, name='register'),
    path('login', views.login, name='login'),
]

