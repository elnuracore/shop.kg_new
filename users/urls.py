from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import CaptchaLoginForm  # Убедитесь, что это имя совпадает с формой в forms.py

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(
        template_name='users/login.html',
        authentication_form=CaptchaLoginForm
    ), name='login'),
    path('profiles/', views.profile_list_view, name='profiles'), # Это ваш Пункт 4
]