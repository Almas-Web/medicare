from django.contrib import admin
from .models import Doctor, ChamberSchedule


class ChamberScheduleInline(admin.TabularInline):
    model = ChamberSchedule
    extra = 1


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "specialization",
        "tenant",
        "bmdc_number",
        "consultation_fee",
        "chamber_room",
        "is_active",
    )
    list_filter = ("is_active", "tenant", "specialization")
    search_fields = ("full_name", "specialization", "bmdc_number", "tenant__name")
    inlines = [ChamberScheduleInline]


@admin.register(ChamberSchedule)
class ChamberScheduleAdmin(admin.ModelAdmin):
    list_display = (
        "doctor",
        "day_of_week",
        "start_time",
        "end_time",
        "max_patients",
        "slot_duration_minutes",
        "is_active",
    )
    list_filter = ("day_of_week", "is_active", "doctor__tenant")
    search_fields = ("doctor__full_name", "doctor__tenant__name")