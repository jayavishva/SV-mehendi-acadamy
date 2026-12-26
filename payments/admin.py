from django.contrib import admin
from .models import Payment, Enrollment
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("transaction_id", "student", "course", "amount", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("transaction_id", "student__username", "student__email")
admin.site.register(Enrollment)
