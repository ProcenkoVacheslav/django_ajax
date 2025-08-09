from django import forms

from tester.models import PostsModel


class CreatePostForm(forms.ModelForm):
    class Meta:
        model = PostsModel
        fields = ['title', 'description']

        labels = {
            'title': 'название',
            'description': 'описание',
        }
        widgets = {
            'title': forms.TextInput(),
            'description': forms.Textarea(),
        }


class UpdateForm(forms.Form):
    operation = forms.CharField()
    id = forms.IntegerField()
