from django.contrib import admin
from .models import Prescription, PrescriptionItem


class PrescriptionItemInline(admin.TabularInline):
    model = PrescriptionItem
    extra = 1


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "patient_name",
        "doctor",
        "tenant",
        "diagnosis",
        "follow_up_date",
        "created_at",
    )
    list_filter = ("tenant", "doctor", "follow_up_date")
    search_fields = ("patient_name", "diagnosis", "doctor__full_name", "tenant__name")
    inlines = [PrescriptionItemInline]


@admin.register(PrescriptionItem)
class PrescriptionItemAdmin(admin.ModelAdmin):
    list_display = ("prescription", "medicine_name", "dosage", "duration", "instructions")
    search_fields = ("medicine_name", "prescription__patient_name")