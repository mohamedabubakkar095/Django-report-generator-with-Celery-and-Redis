from django.urls import path
from .views import create_report, report_status

urlpatterns = [
    path("report/<str:name>/", create_report),
    path("status/<str:task_id>/", report_status),
]