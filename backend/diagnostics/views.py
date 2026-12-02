from rest_framework import viewsets, permissions
from .models import DiagnosticTest, LabReport
from .serializers import DiagnosticTestSerializer, LabReportSerializer


class DiagnosticTestViewSet(viewsets.ModelViewSet):
    serializer_class = DiagnosticTestSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = DiagnosticTest.objects.select_related("tenant")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        category = self.request.query_params.get("category")
        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        if category:
            queryset = queryset.filter(category__iexact=category)
        return queryset


class LabReportViewSet(viewsets.ModelViewSet):
    serializer_class = LabReportSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = LabReport.objects.select_related("tenant", "test", "appointment", "patient_user")
        tenant_slug = self.request.headers.get("X-Tenant-Slug") or self.request.query_params.get("tenant")
        report_code = self.request.query_params.get("report_code")
        phone = self.request.query_params.get("phone")
        report_status = self.request.query_params.get("status")

        if tenant_slug:
            queryset = queryset.filter(tenant__slug=tenant_slug)
        if report_code:
            queryset = queryset.filter(report_code__iexact=report_code)
        if phone:
            queryset = queryset.filter(patient_phone__icontains=phone)
        if report_status:
            queryset = queryset.filter(status=report_status)
        return queryset