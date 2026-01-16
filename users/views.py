from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomRegistrationForm # Проверьте имя вашей формы регистрации
from .models import CustomUser

# Эту функцию ищет ваш urls.py
def register_view(request):
    if request.method == 'POST':
        form = CustomRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profiles') # Перенаправление на список анкет
    else:
        form = CustomRegistrationForm()
    return render(request, 'users/register.html', {'form': form})

# Эту функцию мы добавили для пункта №4 ДЗ
def profile_list_view(request):
    users = CustomUser.objects.all()
    return render(request, 'users/profiles.html', {'users': users})