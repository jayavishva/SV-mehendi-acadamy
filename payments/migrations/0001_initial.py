import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
class Migration(migrations.Migration):
    initial = True
    dependencies = [("academy","0001_initial"), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Payment", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("amount", models.DecimalField(decimal_places=2,max_digits=10)),
            ("transaction_id", models.CharField(max_length=100,unique=True)),
            ("proof", models.ImageField(upload_to="payment_proofs/")),
            ("status", models.CharField(choices=[("pending","Pending"),("approved","Approved"),("rejected","Rejected")],default="pending",max_length=12)),
            ("admin_note", models.TextField(blank=True)), ("created_at", models.DateTimeField(auto_now_add=True)),
            ("reviewed_at", models.DateTimeField(blank=True,null=True)),
            ("course", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="payments",to="academy.course")),
            ("reviewed_by", models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.SET_NULL,related_name="reviewed_academy_payments",to=settings.AUTH_USER_MODEL)),
            ("student", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="academy_payments",to=settings.AUTH_USER_MODEL)),
        ], options={"ordering":["-created_at"]}),
        migrations.CreateModel(name="Enrollment", fields=[
            ("id", models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),
            ("enrolled_at",models.DateTimeField(auto_now_add=True)),("is_active",models.BooleanField(default=True)),
            ("course",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="enrollments",to="academy.course")),
            ("payment",models.OneToOneField(on_delete=django.db.models.deletion.PROTECT,related_name="enrollment",to="payments.payment")),
            ("student",models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name="academy_enrollments",to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.AddConstraint(model_name="enrollment",constraint=models.UniqueConstraint(fields=("student","course"),name="unique_student_course_enrollment")),
    ]
