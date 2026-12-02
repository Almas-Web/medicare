from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet, ChamberScheduleViewSet

router = DefaultRouter()
router.register(r"doctors", DoctorViewSet, basename="doctor")
router.register(r"schedules", ChamberScheduleViewSet, basename="schedule")

urlpatterns = [
    path("", include(router.urls)),
]