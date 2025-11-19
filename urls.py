from django.urls import path
from .views import AttendanceAPI

urlpatterns = [
    path("attendance/", AttendanceAPI.as_view()),
]
