from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from posts.models import Post
from .models import Profile
from .forms import RegisterForm, ProfileForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("onboarding")
    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {"form": form})


@login_required
def onboarding(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.onboarded = True
            profile.save()
            form.save()
            return redirect("feed")
    else:
        form = ProfileForm(instance=profile, user=request.user)

    return render(request, "registration/onboarding.html", {"form": form})


@login_required
def edit_profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            return redirect("profile", username=request.user.username)
    else:
        form = ProfileForm(instance=profile, user=request.user)

    return render(request, "registration/edit_profile.html", {"form": form})


def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(owner=profile_user).order_by("-created_at")

    return render(request, "accounts/profile.html", {
        "profile_user": profile_user,
        "posts": posts,
    })


from .models import Profile, Follow

@login_required
def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    Profile.objects.get_or_create(user=profile_user)
    posts = Post.objects.filter(owner=profile_user).order_by("-created_at")

    is_following = False
    if request.user.is_authenticated and request.user != profile_user:
        is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()

    return render(request, "accounts/profile.html", {
        "profile_user": profile_user,
        "posts": posts,
        "followers_count": profile_user.followers.count(),
        "following_count": profile_user.following.count(),
        "is_following": is_following,
    })


@login_required
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)

    if request.method == "POST" and target != request.user:
        follow = Follow.objects.filter(follower=request.user, following=target)
        if follow.exists():
            follow.delete()
        else:
            Follow.objects.create(follower=request.user, following=target)

    return redirect("profile", username=username)