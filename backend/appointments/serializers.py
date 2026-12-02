from rest_framework import serializers
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source="doctor.full_name", read_only=True)
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "doctor",
            "doctor_name",
            "schedule",
            "patient_user",
            "patient_name",
            "patient_phone",
            "patient_age",
            "patient_gender",
            "appointment_date",
            "serial_number",
            "visit_type",
            "status",
            "status_display",
            "fee_charged",
            "chief_complaint",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "tenant", "serial_number", "created_at", "updated_at"]

    def validate(self, attrs):
        doctor = attrs.get("doctor", getattr(self.instance, "doctor", None))
        schedule = attrs.get("schedule", getattr(self.instance, "schedule", None))
        if doctor and schedule and schedule.doctor_id != doctor.id:
            raise serializers.ValidationError("Selected schedule does not belong to this doctor.")
        return attrs