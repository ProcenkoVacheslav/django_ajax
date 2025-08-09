from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction
from django.http import HttpResponseBadRequest, HttpResponse, Http404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from tester.forms import CreatePostForm, UpdateForm
from tester.models import PostsModel
from tester.utils import DataMixin


class PostsView(DataMixin, ListView):
    template_name = 'tester/posts_view.html'
    title_page = 'посты'
    context_object_name = 'posts'

    def get_queryset(self):
        return PostsModel.object.all()


class CreatePostView(DataMixin, CreateView):
    template_name = 'tester/create_post_view.html'
    title_page = 'добавить пост'
    success_url = reverse_lazy('posts')
    form_class = CreatePostForm

    def form_valid(self, form):
        post = form.save()
        return super().form_valid(form)


def update_likes(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('invalid method')

    form = UpdateForm(request.POST)
    if not form.is_valid():
        return HttpResponseBadRequest()

    data = form.cleaned_data

    with transaction.atomic():
        try:
            obj = PostsModel.object.select_for_update().get(pk=data['id'])
            obj.likes += 1 if data['operation'] == 'like' else - 1
            obj.save()
            return HttpResponse(str(obj.likes))

        except ObjectDoesNotExist:
            raise Http404('not found')

    return HttpResponse('ok')
