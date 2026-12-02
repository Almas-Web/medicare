from rest_framework import serializers
from .models import DiagnosticTest, LabReport


class DiagnosticTestSerializer(serializers.ModelSerializer):
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    discounted_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = DiagnosticTest
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "code",
            "name",
            "category",
            "sample_type",
            "price",
            "discount_percent",
            "discounted_price",
            "delivery_hours",
            "preparation_notes",
            "is_active",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "discounted_price", "created_at", "updated_at"]


class LabReportSerializer(serializers.ModelSerializer):
    test_name = serializers.CharField(source="test.name", read_only=True)
    test_code = serializers.CharField(source="test.code", read_only=True)
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = LabReport
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "test",
            "test_code",
            "test_name",
            "appointment",
            "patient_user",
            "patient_name",
            "patient_phone",
            "report_code",
            "status",
            "status_display",
            "report_file_url",
            "remarks",
            "collected_at",
            "ready_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "tenant", "created_at", "updated_at"]