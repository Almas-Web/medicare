from rest_framework import serializers
from .models import Prescription, PrescriptionItem


class PrescriptionItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionItem
        fields = ["id", "prescription", "medicine_name", "dosage", "duration", "instructions"]
        read_only_fields = ["id"]


class PrescriptionSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source="doctor.full_name", read_only=True)
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    items = PrescriptionItemSerializer(many=True, read_only=True)

    class Meta:
        model = Prescription
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "appointment",
            "doctor",
            "doctor_name",
            "patient_name",
            "patient_phone",
            "patient_age",
            "diagnosis",
            "clinical_notes",
            "advice",
            "follow_up_date",
            "items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "tenant", "created_at", "updated_at"]