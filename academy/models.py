from django.db import models
from django.utils.text import slugify

class Course(models.Model):
    LEVELS = [("beginner", "Beginner"), ("advanced", "Advanced")]
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True, blank=True)
    level = models.CharField(max_length=20, choices=LEVELS)
    short_description = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["price", "title"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=180)
    description = models.TextField(blank=True)
    video_file = models.FileField(upload_to="course_videos/")
    order = models.PositiveIntegerField(default=1)
    is_preview = models.BooleanField(default=False)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["order"]
        unique_together = ("course", "order")

    def __str__(self):
        return f"{self.course.title} - {self.title}"
