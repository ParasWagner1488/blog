from django.contrib.auth import login, views
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.urls import path


def register(request):
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if form.is_valid():
        login(request, form.save())
        return redirect('/')
    return render(request, 'form.html', {'form': form, 'heading': 'Регистрация'})


app_name = 'users'
urlpatterns = [
    path('register/', register, name='register'),
    path('login/', views.LoginView.as_view(template_name='form.html', extra_context={'heading':'Вход'}), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
]
