from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name="Course", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)), ("slug", models.SlugField(blank=True, unique=True)),
            ("level", models.CharField(choices=[("beginner","Beginner"),("advanced","Advanced")], max_length=20)),
            ("short_description", models.CharField(max_length=255)), ("description", models.TextField()),
            ("price", models.DecimalField(decimal_places=2, max_digits=10)), ("duration", models.CharField(blank=True,max_length=100)),
            ("is_active", models.BooleanField(default=True)), ("created_at", models.DateTimeField(auto_now_add=True)),
        ]),
        migrations.CreateModel(name="Lesson", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=180)), ("description", models.TextField(blank=True)),
            ("video_file", models.FileField(upload_to="course_videos/")), ("order", models.PositiveIntegerField(default=1)),
            ("is_preview", models.BooleanField(default=False)), ("is_published", models.BooleanField(default=False)),
            ("course", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="lessons", to="academy.course")),
        ], options={"ordering":["order"],"unique_together":{("course","order")}}),
    ]
