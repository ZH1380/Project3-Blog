from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm, ProfileForm, RegisterForm
from .models import BlogPost, Profile


def home(request):
    """Public homepage: introduction + every post, newest first."""
    posts = BlogPost.objects.select_related('owner').all()
    owner = get_user_model().objects.filter(is_superuser=True).order_by('pk').first()
    owner_profile = Profile.objects.filter(user=owner).first() if owner else None
    owner_avatar = owner_profile.avatar.url if owner_profile and owner_profile.avatar else None
    return render(request, 'blogs/home.html', {
        'posts': posts,
        'post_count': posts.count(),
        'owner_avatar': owner_avatar,
    })


def detail(request, pk):
    """Public article page. Only the owner sees the edit button."""
    post = get_object_or_404(BlogPost.objects.select_related('owner'), pk=pk)
    can_edit = request.user.is_authenticated and request.user == post.owner
    return render(request, 'blogs/detail.html', {
        'post': post,
        'can_edit': can_edit,
    })


def register(request):
    """Guest can create a normal account and is logged in immediately."""
    if request.user.is_authenticated:
        return redirect('blogs:home')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, '账号已创建，已自动登录。')
        return redirect('blogs:home')
    return render(request, 'registration/register.html', {'form': form})


@login_required
def profile(request):
    """Let a signed-in user upload an avatar for the default/current image."""
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile_obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, '头像已更新。')
        return redirect('blogs:home')
    return render(request, 'blogs/profile.html', {
        'form': form,
        'profile': profile_obj,
    })


@login_required
def new_post(request):
    """Signed-in users can publish a post; owner is the current user."""
    form = PostForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        post = form.save(commit=False)
        post.owner = request.user
        post.save()
        messages.success(request, '文章已发布。')
        return redirect('blogs:detail', pk=post.pk)
    return render(request, 'blogs/new_post.html', {'form': form})


@login_required
def edit_post(request, pk):
    """Only the owner can edit; everyone else gets a 403."""
    post = get_object_or_404(BlogPost.objects.select_related('owner'), pk=pk)
    if post.owner != request.user:
        raise PermissionDenied('只有文章作者本人可以编辑这篇文章。')

    form = PostForm(request.POST or None, instance=post)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, '文章已更新。')
        return redirect('blogs:detail', pk=post.pk)
    return render(request, 'blogs/edit_post.html', {
        'form': form,
        'post': post,
    })
