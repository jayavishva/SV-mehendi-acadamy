from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import StudentLoginView, register, profile
app_name = "accounts"
urlpatterns = [
    path("login/", StudentLoginView.as_view(), name="login"),
    path("register/", register, name="register"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("profile/", profile, name="profile"),
]
