from rest_framework import viewsets, permissions
from .models import Prescription, PrescriptionItem
from .serializers import PrescriptionSerializer, PrescriptionItemSerializer


class PrescriptionViewSet(viewsets.ModelViewSet):
    serializer_class = PrescriptionSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Prescription.objects.select_related("tenant", "doctor", "appointment").prefetch_related("items")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        doctor_id = self.request.query_params.get("doctor")
        appointment_id = self.request.query_params.get("appointment")

        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        if appointment_id:
            queryset = queryset.filter(appointment_id=appointment_id)
        return queryset


class PrescriptionItemViewSet(viewsets.ModelViewSet):
    serializer_class = PrescriptionItemSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = PrescriptionItem.objects.select_related("prescription", "prescription__tenant")
        prescription_id = self.request.query_params.get("prescription")
        if prescription_id:
            queryset = queryset.filter(prescription_id=prescription_id)
        return queryset