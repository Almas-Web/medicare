from rest_framework import serializers
from .models import Invoice, InvoiceItem


class InvoiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvoiceItem
        fields = ["id", "invoice", "description", "quantity", "unit_price", "line_total"]
        read_only_fields = ["id", "line_total"]


class InvoiceSerializer(serializers.ModelSerializer):
    tenant_slug = serializers.CharField(source="tenant.slug", read_only=True)
    due_amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    items = InvoiceItemSerializer(many=True, read_only=True)

    class Meta:
        model = Invoice
        fields = [
            "id",
            "tenant",
            "tenant_slug",
            "appointment",
            "invoice_number",
            "patient_name",
            "patient_phone",
            "subtotal",
            "discount",
            "total_amount",
            "paid_amount",
            "due_amount",
            "payment_method",
            "payment_status",
            "items",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "subtotal", "total_amount", "due_amount", "created_at", "updated_at"]
        