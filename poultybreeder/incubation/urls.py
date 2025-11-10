
from django.urls import path
from . import views
from .views import user_login

urlpatterns = [
    path('login/', user_login, name='login'),
    path('', views.dashboard, name='dashboard')
]