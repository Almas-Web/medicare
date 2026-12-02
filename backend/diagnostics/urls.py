from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DiagnosticTestViewSet, LabReportViewSet

router = DefaultRouter()
router.register(r"tests", DiagnosticTestViewSet, basename="diagnostic-test")
router.register(r"lab-reports", LabReportViewSet, basename="lab-report")

urlpatterns = [
    path("", include(router.urls)),
]