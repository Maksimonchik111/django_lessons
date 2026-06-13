from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.views import generic

from . import forms, models


class RegisterView(generic.FormView):
    template_name = 'users/register.html'
    form_class = forms.CustomRegisterForm
    success_url = '/login/'

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class AuthLoginView(LoginView):
    template_name = 'users/login.html'
    form_class = AuthenticationForm

    def get_success_url(self):
        return '/user_list/'


class AuthLogoutView(LogoutView):
    next_page = '/login/'


class UserListView(generic.ListView):
    template_name = 'users/user_list.html'
    model = models.CustomUser
    context_object_name = 'users'

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')