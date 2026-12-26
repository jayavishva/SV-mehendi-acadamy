from django.urls import path
from . import views
app_name = "administrators"
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("payments/", views.payment_list, name="payments"),
    path("payment-proof/<int:payment_id>/", views.payment_proof, name="payment_proof"),
    path("payments/<int:payment_id>/review/", views.review_payment, name="review_payment"),
    path("courses/", views.course_list, name="courses"),
    path("courses/<int:course_id>/toggle/", views.toggle_course, name="toggle_course"),
]
