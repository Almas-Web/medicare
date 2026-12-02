from django.db import models


class Prescription(models.Model):
    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="prescriptions",
    )
    appointment = models.OneToOneField(
        "appointments.Appointment",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="prescription",
    )
    doctor = models.ForeignKey(
        "doctors.Doctor",
        on_delete=models.CASCADE,
        related_name="prescriptions",
    )
    patient_name = models.CharField(max_length=180)
    patient_phone = models.CharField(max_length=20, blank=True)
    patient_age = models.PositiveIntegerField(null=True, blank=True)
    diagnosis = models.TextField()
    clinical_notes = models.TextField(blank=True)
    advice = models.TextField(blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.tenant_id and self.doctor_id:
            self.tenant_id = self.doctor.tenant_id
        if self.appointment_id and not self.patient_name:
            self.patient_name = self.appointment.patient_name
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Rx #{self.id} - {self.patient_name} (Dr. {self.doctor.full_name})"


class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(
        Prescription,
        on_delete=models.CASCADE,
        related_name="items",
    )
    medicine_name = models.CharField(max_length=200)
    dosage = models.CharField(max_length=120, help_text="e.g. 1+0+1 or 500mg")
    duration = models.CharField(max_length=120, help_text="e.g. 7 days")
    instructions = models.CharField(max_length=255, blank=True, help_text="e.g. After meal")

    def __str__(self):
        return f"{self.medicine_name} ({self.dosage}) - {self.duration}"