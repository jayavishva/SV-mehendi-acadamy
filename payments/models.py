from django.conf import settings
from django.db import models
from academy.models import Course

class Payment(models.Model):
    STATUSES = [("pending", "Pending"), ("approved", "Approved"), ("rejected", "Rejected")]
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="academy_payments")
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_id = models.CharField(max_length=100, unique=True)
    proof = models.ImageField(upload_to="payment_proofs/")
    status = models.CharField(max_length=12, choices=STATUSES, default="pending")
    admin_note = models.TextField(blank=True)
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="reviewed_academy_payments")
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.transaction_id} ({self.status})"

class Enrollment(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="academy_enrollments")
    course = models.ForeignKey(Course, on_delete=models.PROTECT, related_name="enrollments")
    payment = models.OneToOneField(Payment, on_delete=models.PROTECT, related_name="enrollment")
    enrolled_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    # Lifetime access: no expiry field by design.

    class Meta:
        constraints = [models.UniqueConstraint(fields=["student", "course"], name="unique_student_course_enrollment")]

    def __str__(self):
        return f"{self.student.username} - {self.course.title}"
