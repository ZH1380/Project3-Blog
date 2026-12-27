from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import BlogPost, Profile


class PostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {
            'title': '标题',
            'text': '正文',
        }
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': '给文章起个标题',
                'maxlength': 160,
            }),
            'text': forms.Textarea(attrs={
                'placeholder': '写下你想分享的内容……',
                'rows': 12,
            }),
        }


class RegisterForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ('username',)
        labels = {'username': '用户名'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'placeholder': '给自己起个用户名',
        })
        self.fields['password1'].widget.attrs.update({
            'placeholder': '输入密码',
        })
        self.fields['password2'].widget.attrs.update({
            'placeholder': '再输入一次密码',
        })
        self.fields['password1'].label = '密码'
        self.fields['password2'].label = '确认密码'
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = '至少 8 位，不能全是数字，也不能和用户名太像。'
        self.fields['password2'].help_text = ''


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['avatar']
        labels = {'avatar': '头像'}
        widgets = {
            'avatar': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }
