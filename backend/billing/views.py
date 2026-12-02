from rest_framework import viewsets, permissions
from .models import Invoice, InvoiceItem
from .serializers import InvoiceSerializer, InvoiceItemSerializer


class InvoiceViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Invoice.objects.select_related("tenant", "appointment").prefetch_related("items")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        payment_status = self.request.query_params.get("status")
        phone = self.request.query_params.get("phone")

        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        if payment_status:
            queryset = queryset.filter(payment_status=payment_status)
        if phone:
            queryset = queryset.filter(patient_phone__icontains=phone)
        return queryset


class InvoiceItemViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceItemSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = InvoiceItem.objects.select_related("invoice", "invoice__tenant")
        invoice_id = self.request.query_params.get("invoice")
        if invoice_id:
            queryset = queryset.filter(invoice_id=invoice_id)
        return queryset