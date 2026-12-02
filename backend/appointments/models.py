from django.conf import settings
from django.db import models, transaction
from django.db.models import Max


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "BOOKED", "Booked"
        CHECKED_IN = "CHECKED_IN", "Checked In"
        IN_CONSULTATION = "IN_CONSULTATION", "In Consultation"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"
        NO_SHOW = "NO_SHOW", "No Show"

    class VisitType(models.TextChoices):
        NEW = "NEW", "New Consultation"
        FOLLOW_UP = "FOLLOW_UP", "Follow-up"
        REPORT_REVIEW = "REPORT_REVIEW", "Report Review"

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    doctor = models.ForeignKey(
        "doctors.Doctor",
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    schedule = models.ForeignKey(
        "doctors.ChamberSchedule",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="appointments",
    )
    patient_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="appointments",
    )
    patient_name = models.CharField(max_length=180)
    patient_phone = models.CharField(max_length=20)
    patient_age = models.PositiveIntegerField(null=True, blank=True)
    patient_gender = models.CharField(max_length=20, blank=True)
    appointment_date = models.DateField()
    serial_number = models.PositiveIntegerField(editable=False)
    visit_type = models.CharField(
        max_length=20,
        choices=VisitType.choices,
        default=VisitType.NEW,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BOOKED,
    )
    fee_charged = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    chief_complaint = models.TextField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["appointment_date", "serial_number"]
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "doctor", "appointment_date", "serial_number"],
                name="unique_serial_per_doctor_day_tenant",
            )
        ]

    def save(self, *args, **kwargs):
        if not self.tenant_id and self.doctor_id:
            self.tenant_id = self.doctor.tenant_id

        if not self.fee_charged and self.doctor_id:
            if self.visit_type == self.VisitType.FOLLOW_UP:
                self.fee_charged = self.doctor.follow_up_fee
            else:
                self.fee_charged = self.doctor.consultation_fee

        if not self.serial_number:
            with transaction.atomic():
                last_serial = (
                    Appointment.objects.select_for_update()
                    .filter(
                        tenant_id=self.tenant_id,
                        doctor_id=self.doctor_id,
                        appointment_date=self.appointment_date,
                    )
                    .aggregate(max_serial=Max("serial_number"))["max_serial"]
                )
                self.serial_number = (last_serial or 0) + 1

        super().save(*args, **kwargs)

    def __str__(self):
        return f"#{self.serial_number} - {self.patient_name} (Dr. {self.doctor.full_name} on {self.appointment_date})"