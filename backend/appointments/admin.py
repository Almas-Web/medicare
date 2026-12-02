from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "serial_number",
        "patient_name",
        "patient_phone",
        "doctor",
        "tenant",
        "appointment_date",
        "visit_type",
        "status",
        "fee_charged",
    )
    list_filter = ("status", "visit_type", "appointment_date", "tenant", "doctor")
    search_fields = ("patient_name", "patient_phone", "doctor__full_name", "tenant__name")
    readonly_fields = ("serial_number", "created_at", "updated_at")