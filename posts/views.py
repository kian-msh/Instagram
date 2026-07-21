from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post, Like, Comment
from .forms import PostForm, CommentForm
from django.contrib.auth.models import User
from django.db.models import Q


@login_required
def feed(request):
    posts = Post.objects.prefetch_related("likes", "comments").order_by("-created_at")
    liked_posts = set(Like.objects.filter(user=request.user).values_list("post_id", flat=True))

    return render(request, "posts/feed.html", {
        "posts": posts,
        "liked_posts": liked_posts,
        "comment_form": CommentForm(),
    })


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user
            post.save()
            return redirect("feed")
    else:
        form = PostForm()

    return render(request, "posts/create_post.html", {"form": form})


@login_required
def edit_post(request, pk):
    post = get_object_or_404(Post, pk=pk, owner=request.user)

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect("feed")
    else:
        form = PostForm(instance=post)

    return render(request, "posts/edit_post.html", {"form": form, "post": post})


@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk, owner=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("feed")

    return render(request, "posts/delete_post.html", {"post": post})


@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like = Like.objects.filter(user=request.user, post=post)

    if like.exists():
        like.delete()
    else:
        Like.objects.create(user=request.user, post=post)

    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()

    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def edit_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk, user=request.user)

    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=comment.post.pk)
    else:
        form = CommentForm(instance=comment)

    return render(request, "posts/edit_comment.html", {"form": form, "comment": comment})


@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    is_authorized = request.user == comment.user or request.user == comment.post.owner

    if request.method == "POST" and is_authorized:
        comment.delete()

    return redirect(request.META.get("HTTP_REFERER", "feed"))


@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post.objects.prefetch_related("comments", "likes"), pk=pk)
    liked = Like.objects.filter(user=request.user, post=post).exists()

    return render(request, "posts/post_detail.html", {
        "post": post,
        "liked": liked,
        "comment_form": CommentForm(),
    })

@login_required
def explore(request):
    query = request.GET.get("q", "").strip()
    users = None

    if query:
        users = User.objects.filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        ).exclude(pk=request.user.pk)[:20]

    posts = Post.objects.order_by("-created_at")

    return render(request, "posts/explore.html", {
        "query": query,
        "users": users,
        "posts": posts,
    })