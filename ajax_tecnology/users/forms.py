from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, PasswordChangeForm


class UserLoginForm(AuthenticationForm):

    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'input-text'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input-text'}))

    class Meta:
        model = get_user_model()
        fields = ['username, password']


class RegisterUserForm(UserCreationForm):

    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'input-text'}))
    email = forms.CharField(widget=forms.TextInput(attrs={'class': 'input-text'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input-text'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input-text'}))

    def clean_email(self):
        email = self.cleaned_data['email']
        if get_user_model().objects.filter(email=email).exists():
            raise forms.ValidationError('Пользователь с такой почтой уже существует')
        else:
            return email

    class Meta:
        model = get_user_model()
        fields = ['username', 'email', 'password1', 'password2']


class ChangeProfileForm(forms.ModelForm):

    class Meta:
        model = get_user_model()

        fields = ('username', 'first_name', 'last_name')
        labels = {
            'username': 'Никнейм',
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'avatar': 'Аватар',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'input-text'}),
            'first_name': forms.TextInput(attrs={'class': 'input-text'}),
            'last_name': forms.TextInput(attrs={'class': 'input-text'}),
        }


class ChangePasswordForm(PasswordChangeForm):
    old_password = forms.CharField(label='Старый пароль', widget=forms.PasswordInput())
    new_password1 = forms.CharField(label='Новый пароль', widget=forms.PasswordInput())
    new_password2 = forms.CharField(label='Пароль повторно', widget=forms.PasswordInput())
