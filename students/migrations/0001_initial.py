import django.db.models.deletion
from django.db import migrations, models
from django.conf import settings
class Migration(migrations.Migration):
    initial = True
    dependencies = [("academy","0001_initial"),("payments","0001_initial"),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="LessonProgress", fields=[
            ("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),
            ("completed",models.BooleanField(default=False)),("completed_at",models.DateTimeField(blank=True,null=True)),
            ("enrollment",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="progress",to="payments.enrollment")),
            ("lesson",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,to="academy.lesson")),
        ]),
        migrations.AddConstraint(model_name="lessonprogress",constraint=models.UniqueConstraint(fields=("enrollment","lesson"),name="unique_enrollment_lesson_progress")),
    ]
