from django.urls import path
from . import views
app_name = "students"
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("course/<int:enrollment_id>/", views.learning, name="learning"),
    path("lesson/<int:lesson_id>/watch/", views.watch_lesson, name="watch"),
    path("lesson/<int:lesson_id>/complete/", views.complete_lesson, name="complete"),
    path("payments/", views.payments, name="payments"),
]
