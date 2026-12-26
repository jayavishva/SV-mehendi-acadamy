from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from .forms import StudentRegistrationForm, ProfileForm

class StudentLoginView(LoginView):
    template_name = "accounts/login.html"

def register(request):
    if request.user.is_authenticated:
        return redirect("students:dashboard")
    form = StudentRegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your student account is ready.")
        return redirect("students:dashboard")
    return render(request, "accounts/register.html", {"form": form})

def profile(request):
    if not request.user.is_authenticated:
        return redirect("accounts:login")
    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("accounts:profile")
    return render(request, "accounts/profile.html", {"form": form})
