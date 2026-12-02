from rest_framework import serializers
from .models import Doctor, ChamberSchedule


class ChamberScheduleSerializer(serializers.ModelSerializer):
    day_name = serializers.CharField(source="get_day_of_week_display", read_only=True)

    class Meta:
        model = ChamberSchedule
        fields = [
            "id",
            "doctor",
            "day_of_week",
            "day_name",
            "start_time",
            "end_time",
            "max_patients",
            "slot_duration_minutes",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate(self, attrs):
        start = attrs.get("start_time", getattr(self.instance, "start_time", None))
        end = attrs.get("end_time", getattr(self.instance, "end_time", None))
        if start and end and end <= start:
            raise serializers.ValidationError("End time must be after start time.")
        return attrs


class DoctorSerializer(serializers.ModelSerializer):
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    schedules = ChamberScheduleSerializer(many=True, read_only=True)

    class Meta:
        model = Doctor
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "user",
            "full_name",
            "specialization",
            "qualification",
            "bmdc_number",
            "consultation_fee",
            "follow_up_fee",
            "chamber_room",
            "bio",
            "is_active",
            "schedules",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]