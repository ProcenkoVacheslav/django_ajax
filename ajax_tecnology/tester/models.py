from django.contrib.auth import get_user_model
from django.db import models


class PostsModel(models.Model):
    title = models.CharField(max_length=40, db_index=True, unique=True)
    description = models.TextField(max_length=500)
    time_create = models.DateTimeField(auto_now_add=True)
    likes = models.IntegerField(default=0)

    object = models.Manager()

    def __str__(self):
        return f'{self.title}'

    class Meta:
        ordering = ['-time_create', 'title']


class LikesModel(models.Model):
    post = models.ForeignKey(PostsModel, on_delete=models.CASCADE)
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)

    object = models.Manager()
