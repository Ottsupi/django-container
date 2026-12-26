from django.urls import path

from . import views

app_name = "profiles"

urlpatterns = [
    path("setup/", views.ProfileSetupView.as_view(), name="setup_form"),
    path("", views.MyProfileRedirectView.as_view(), name="my_profile_detail"),
    path("<str:username>/", views.ProfileDetailView.as_view(), name="profile_detail"),
]
