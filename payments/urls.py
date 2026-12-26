from django.urls import path
from . import views
app_name = "payments"
urlpatterns = [
    path("submit/<slug:slug>/", views.submit_payment, name="submit"),
]
