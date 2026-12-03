from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .forms import CriacaoUserForm
# Create your views here.


class Login(LoginView):
    template_name = 'users/login.html'

class Logout(LogoutView):
    template_name = 'users/login.html'

class CreateUserView(CreateView):
    form_class = CriacaoUserForm
    template_name = 'users/create.html'
    success_url = reverse_lazy('users:login')