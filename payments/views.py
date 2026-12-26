from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from academy.models import Course
from .forms import PaymentSubmissionForm
from .models import Payment, Enrollment

@login_required
def submit_payment(request, slug):
    course = get_object_or_404(Course, slug=slug, is_active=True)
    if Enrollment.objects.filter(student=request.user, course=course, is_active=True).exists():
        messages.info(request, "You already have access to this course.")
        return redirect("students:dashboard")
    form = PaymentSubmissionForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        payment = form.save(commit=False)
        payment.student = request.user
        payment.course = course
        payment.amount = course.price
        payment.save()
        messages.success(request, "Payment proof submitted. Access will be enabled after admin verification.")
        return redirect("students:payments")
    return render(request, "payments/submit.html", {
        "course": course, "form": form, "upi_id": settings.UPI_ID, "upi_name": settings.UPI_NAME
    })

@login_required
def payment_history(request):
    payments = Payment.objects.filter(student=request.user).select_related("course")
    return render(request, "students/payments.html", {"payments": payments})
