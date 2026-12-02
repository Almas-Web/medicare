from rest_framework import viewsets, permissions
from .models import Doctor, ChamberSchedule
from .serializers import DoctorSerializer, ChamberScheduleSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Doctor.objects.select_related("tenant", "user").prefetch_related("schedules")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        return queryset


class ChamberScheduleViewSet(viewsets.ModelViewSet):
    serializer_class = ChamberScheduleSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = ChamberSchedule.objects.select_related("doctor", "doctor__tenant")
        doctor_id = self.request.query_params.get("doctor")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        if tenant_slug:
            queryset = queryset.filter(doctor__tenant__slug=tenant_slug)
        return queryset