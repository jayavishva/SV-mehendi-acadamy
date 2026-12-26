from django.shortcuts import render, get_object_or_404
from .models import Course

def home(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, "academy/home.html", {"courses": courses})

def course_list(request):
    courses = Course.objects.filter(is_active=True)
    return render(request, "academy/courses.html", {"courses": courses})

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug, is_active=True)
    return render(request, "academy/course_detail.html", {"course": course})
