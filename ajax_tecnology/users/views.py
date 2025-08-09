from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.contrib.auth import logout, get_user_model
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, FormView, TemplateView

from tester.utils import DataMixin
from .forms import UserLoginForm, RegisterUserForm, ChangePasswordForm, ChangeProfileForm


class LoginClassView(DataMixin, LoginView):
    template_name = 'users/login.html'
    title_page = 'аторизация'
    form_class = UserLoginForm
    active_page = 'None'

    def get_success_url(self):
        return reverse_lazy('home')


class RegisterView(DataMixin, CreateView):
    template_name = 'users/register.html'
    title_page = 'зарегестрироваться'
    form_class = RegisterUserForm
    success_url = reverse_lazy('users:login')
    active_page = 'None'

    def form_valid(self, form):
        user = form.save(commit=False)
        return super().form_valid(form)


class ProfileView(DataMixin, LoginRequiredMixin, ListView):
    template_name = 'users/profile.html'
    model = get_user_model()
    context_object_name = 'user'
    title_page = 'профиль'
    active_page = 'None'

    def get_queryset(self):
        return self.request.user


class ChangeProfileView(DataMixin, LoginRequiredMixin, FormView):
    template_name = 'users/change_profile.html'
    form_class = ChangeProfileForm
    success_url = reverse_lazy('users:profile')
    context_object_name = 'profile'
    title_page = 'изменить профиль'
    active_page = 'None'

    def get_initial(self):
        self.initial['username'] = self.request.user.username
        self.initial['first_name'] = self.request.user.first_name
        self.initial['last_name'] = self.request.user.last_name

        return super().get_initial()

    def form_valid(self, form):
        user = get_user_model().objects.get(email=self.request.user.email)

        user.username = form.cleaned_data['username']
        user.first_name = form.cleaned_data['first_name']
        user.last_name = form.cleaned_data['last_name']
        user.save(update_fields=['username', 'first_name', 'last_name'])

        return super().form_valid(form)


class ChangePasswordView(PasswordChangeView, DataMixin, LoginRequiredMixin):
    template_name = 'users/change_password.html'
    success_url = reverse_lazy('users:password_change_done')
    form_class = ChangePasswordForm
    active_page = 'None'


def logout_user(request):
    logout(request)
    return redirect('users:login')


class PageNotFoundView(DataMixin, TemplateView):
    title_page = 'страница не найдена'
    template_name = 'users/error404.html'
    active_page = 'None'


class AccessDeniedView(DataMixin, TemplateView):
    title_page = 'доступ запрещён'
    template_name = 'users/error403.html'
    active_page = 'None'


class ServerErrorView(DataMixin, TemplateView):
    title_page = 'ошибка сервера'
    template_name = 'users/error500.html'
    active_page = 'None'


class NotReadView(DataMixin, TemplateView):
    title_page = 'не корректный запрос'
    template_name = 'users/error400html'
    active_page = 'None'
