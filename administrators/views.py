from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db import transaction
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from payments.models import Payment, Enrollment
from academy.models import Course, Lesson
from django.contrib.auth.models import User

@staff_member_required(login_url="/accounts/login/")
def dashboard(request):
    context = {
        "student_count": User.objects.filter(is_staff=False, is_superuser=False).count(),
        "course_count": Course.objects.count(),
        "pending_count": Payment.objects.filter(status="pending").count(),
        "enrollment_count": Enrollment.objects.filter(is_active=True).count(),
    }
    return render(request, "administrators/dashboard.html", context)

@staff_member_required(login_url="/accounts/login/")
def payment_list(request):
    records = Payment.objects.select_related("student", "course", "reviewed_by")
    status = request.GET.get("status")
    if status in ("pending", "approved", "rejected"):
        records = records.filter(status=status)
    return render(request, "administrators/payments.html", {"payments": records, "current_status": status or ""})

@staff_member_required(login_url="/accounts/login/")
def review_payment(request, payment_id):
    if request.method != "POST":
        return redirect("administrators:payments")
    with transaction.atomic():
        payment = get_object_or_404(Payment.objects.select_for_update(), id=payment_id)
        if payment.status != "pending":
            messages.warning(request, "This payment has already been reviewed.")
            return redirect("administrators:payments")
        action = request.POST.get("action")
        note = request.POST.get("admin_note", "").strip()
        if action == "approve":
            payment.status = "approved"
            payment.reviewed_by = request.user
            payment.reviewed_at = timezone.now()
            payment.admin_note = note
            payment.save()
            Enrollment.objects.get_or_create(
                student=payment.student, course=payment.course,
                defaults={"payment": payment, "is_active": True}
            )
            messages.success(request, "Payment approved and course enrollment activated.")
        elif action == "reject":
            payment.status = "rejected"
            payment.reviewed_by = request.user
            payment.reviewed_at = timezone.now()
            payment.admin_note = note or "Payment could not be verified."
            payment.save()
            messages.success(request, "Payment rejected.")
        else:
            messages.error(request, "Invalid review action.")
    return redirect("administrators:payments")

@staff_member_required(login_url="/accounts/login/")
def course_list(request):
    courses = Course.objects.all()
    return render(request, "administrators/courses.html", {"courses": courses})

@staff_member_required(login_url="/accounts/login/")
def toggle_course(request, course_id):
    if request.method == "POST":
        course = get_object_or_404(Course, id=course_id)
        course.is_active = not course.is_active
        course.save(update_fields=["is_active"])
    return redirect("administrators:courses")


@staff_member_required(login_url="/accounts/login/")
def payment_proof(request, payment_id):
    from django.http import FileResponse, Http404
    payment = get_object_or_404(Payment, id=payment_id)
    if not payment.proof:
        raise Http404("Payment proof not found.")
    # This endpoint is staff-only; the upload is never exposed as a public media URL.
    return FileResponse(payment.proof.open("rb"), content_type="image/jpeg")
