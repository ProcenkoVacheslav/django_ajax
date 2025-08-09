from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models


class User(AbstractUser):

    username = models.CharField(max_length=50, unique=False, null=False, blank=False)

    class Status(models.IntegerChoices):
        GUEST = 3, 'Гость'
        ADMIN = 4, 'Администратор'

    city = models.CharField(max_length=30, blank=True, null=True, verbose_name='Город')
    status = models.IntegerField(choices=tuple(map(lambda x: (bool(x[0]), x[1]), Status.choices)),
                                 default=Status.GUEST)
    age = models.IntegerField(blank=True, null=True, verbose_name='Возраст')

    object = UserManager()

    def is_admin(self):
        if self.status == self.Status.ADMIN:
            return True
        else:
            return False

    def __repr__(self):
        return f'Пользователь - {self.username}'
