from django.contrib import admin
from .models import Course, Lesson
class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "level", "price", "is_active")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [LessonInline]
admin.site.register(Lesson)
