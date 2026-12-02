from django.conf import settings
from django.db import models


class DiagnosticTest(models.Model):
    class SampleType(models.TextChoices):
        BLOOD = "BLOOD", "Blood"
        URINE = "URINE", "Urine"
        STOOL = "STOOL", "Stool"
        SWAB = "SWAB", "Swab"
        IMAGING = "IMAGING", "Imaging / Scan"
        OTHER = "OTHER", "Other"

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="diagnostic_tests",
    )
    code = models.CharField(max_length=40)
    name = models.CharField(max_length=180)
    category = models.CharField(max_length=100, blank=True)
    sample_type = models.CharField(
        max_length=20,
        choices=SampleType.choices,
        default=SampleType.BLOOD,
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    delivery_hours = models.PositiveIntegerField(default=24)
    preparation_notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "code"],
                name="unique_test_code_per_tenant",
            )
        ]

    @property
    def discounted_price(self):
        if self.discount_percent and self.discount_percent > 0:
            discount_amount = (self.price * self.discount_percent) / 100
            return round(self.price - discount_amount, 2)
        return self.price

    def __str__(self):
        return f"{self.code} - {self.name} ({self.tenant.slug})"


class LabReport(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending Sample"
        SAMPLE_COLLECTED = "SAMPLE_COLLECTED", "Sample Collected"
        PROCESSING = "PROCESSING", "Processing"
        READY = "READY", "Report Ready"
        DELIVERED = "DELIVERED", "Delivered"

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="lab_reports",
    )
    test = models.ForeignKey(
        DiagnosticTest,
        on_delete=models.CASCADE,
        related_name="reports",
    )
    appointment = models.ForeignKey(
        "appointments.Appointment",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lab_reports",
    )
    patient_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="lab_reports",
    )
    patient_name = models.CharField(max_length=180)
    patient_phone = models.CharField(max_length=20)
    report_code = models.CharField(max_length=60, unique=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    report_file_url = models.URLField(max_length=500, blank=True)
    remarks = models.TextField(blank=True)
    collected_at = models.DateTimeField(null=True, blank=True)
    ready_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.tenant_id and self.test_id:
            self.tenant_id = self.test.tenant_id
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.report_code} - {self.patient_name} ({self.test.name})"