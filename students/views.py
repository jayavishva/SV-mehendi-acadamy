from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from payments.models import Enrollment, Payment
from academy.models import Lesson
from .models import LessonProgress

@login_required
def dashboard(request):
    enrollments = Enrollment.objects.filter(student=request.user, is_active=True).select_related("course")
    pending = Payment.objects.filter(student=request.user, status="pending").count()
    return render(request, "students/dashboard.html", {"enrollments": enrollments, "pending_count": pending})

@login_required
def learning(request, enrollment_id):
    enrollment = get_object_or_404(Enrollment, id=enrollment_id, student=request.user, is_active=True)
    lessons = enrollment.course.lessons.filter(is_published=True)
    return render(request, "students/learning.html", {"enrollment": enrollment, "lessons": lessons})

@login_required
def watch_lesson(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id, is_published=True)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=lesson.course, is_active=True)
    if not lesson.video_file:
        raise Http404("Video is not available.")
    # Stream through Django only after checking the student's active enrollment.
    return FileResponse(lesson.video_file.open("rb"), content_type="video/mp4")

@login_required
def complete_lesson(request, lesson_id):
    if request.method != "POST":
        raise Http404()
    lesson = get_object_or_404(Lesson, id=lesson_id, is_published=True)
    enrollment = get_object_or_404(Enrollment, student=request.user, course=lesson.course, is_active=True)
    progress, _ = LessonProgress.objects.get_or_create(enrollment=enrollment, lesson=lesson)
    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()
    messages.success(request, "Lesson marked complete.")
    return redirect("students:learning", enrollment_id=enrollment.id)

@login_required
def payments(request):
    records = Payment.objects.filter(student=request.user).select_related("course")
    return render(request, "students/payments.html", {"payments": records})
