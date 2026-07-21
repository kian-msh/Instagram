from django.urls import path
from . import views

urlpatterns = [
    path("", views.feed, name="feed"),
    path("create/", views.create_post, name="create_post"),
    path("edit/<int:pk>/", views.edit_post, name="edit_post"),
    path("delete/<int:pk>/", views.delete_post, name="delete_post"),
    path("like/<int:pk>/", views.toggle_like, name="toggle_like"),
    path("comment/<int:pk>/", views.add_comment, name="add_comment"),
    path("comment/edit/<int:pk>/", views.edit_comment, name="edit_comment"),
    path("comment/delete/<int:pk>/", views.delete_comment, name="delete_comment"),
    path("post/<int:pk>/", views.post_detail, name="post_detail"),
    path("explore/", views.explore, name="explore"),
]