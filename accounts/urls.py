from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("onboarding/", views.onboarding, name="onboarding"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),
    path("profile/<str:username>/", views.profile, name="profile"),
    path("follow/<str:username>/", views.toggle_follow, name="toggle_follow"),
]