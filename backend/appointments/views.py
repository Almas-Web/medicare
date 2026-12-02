from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Appointment.objects.select_related("tenant", "doctor", "schedule", "patient_user")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        doctor_id = self.request.query_params.get("doctor")
        appt_date = self.request.query_params.get("date")
        appt_status = self.request.query_params.get("status")

        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        if appt_date:
            queryset = queryset.filter(appointment_date=appt_date)
        if appt_status:
            queryset = queryset.filter(status=appt_status)
        return queryset

    @action(detail=True, methods=["patch"], url_path="status")
    def update_status(self, request, pk=None):
        appointment = self.get_object()
        new_status = request.data.get("status")
        valid_statuses = {choice[0] for choice in Appointment.Status.choices}
        if new_status not in valid_statuses:
            return Response(
                {"detail": f"Invalid status. Allowed values: {sorted(valid_statuses)}"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        appointment.status = new_status
        appointment.save(update_fields=["status", "updated_at"])
        return Response(AppointmentSerializer(appointment).data, status=status.HTTP_200_OK)