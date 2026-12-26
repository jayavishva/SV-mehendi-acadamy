from django.conf import settings
from django.db import models
from payments.models import Enrollment
from academy.models import Lesson

class LessonProgress(models.Model):
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name="progress")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["enrollment", "lesson"], name="unique_enrollment_lesson_progress")]
