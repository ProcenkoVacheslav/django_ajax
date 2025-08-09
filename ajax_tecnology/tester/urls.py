from django.urls import path

from . import views

urlpatterns = [
    path('posts/', views.PostsView.as_view(), name='posts'),
    path('create_post/', views.CreatePostView.as_view(), name='create_post'),
    path('update_likes/', views.update_likes, name='update')
]
