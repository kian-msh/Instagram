from django.contrib import admin
from accounts.models import Profile
from .models import Post, Like, Comment

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Like)
admin.site.register(Comment)