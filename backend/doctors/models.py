from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Doctor(models.Model):
    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="doctors",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="doctor_profiles",
    )
    full_name = models.CharField(max_length=180)
    specialization = models.CharField(max_length=150)
    qualification = models.CharField(max_length=255)
    bmdc_number = models.CharField(max_length=50, blank=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=500)
    follow_up_fee = models.DecimalField(max_digits=10, decimal_places=2, default=300)
    chamber_room = models.CharField(max_length=80, blank=True)
    bio = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["full_name"]
        constraints = [
            models.UniqueConstraint(
                fields=["tenant", "bmdc_number"],
                condition=~models.Q(bmdc_number=""),
                name="unique_doctor_bmdc_per_tenant",
            )
        ]

    def __str__(self):
        return f"Dr. {self.full_name} ({self.specialization}) - {self.tenant.slug}"


class ChamberSchedule(models.Model):
    class DayOfWeek(models.IntegerChoices):
        SATURDAY = 6, "Saturday"
        SUNDAY = 0, "Sunday"
        MONDAY = 1, "Monday"
        TUESDAY = 2, "Tuesday"
        WEDNESDAY = 3, "Wednesday"
        THURSDAY = 4, "Thursday"
        FRIDAY = 5, "Friday"

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="schedules",
    )
    day_of_week = models.IntegerField(choices=DayOfWeek.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    max_patients = models.PositiveIntegerField(default=20)
    slot_duration_minutes = models.PositiveIntegerField(default=15)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["day_of_week", "start_time"]
        unique_together = ("doctor", "day_of_week", "start_time")

    def clean(self):
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError("End time must be after start time.")

    def __str__(self):
        return f"{self.doctor.full_name} - {self.get_day_of_week_display()} ({self.start_time} - {self.end_time})"