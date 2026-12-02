from django.contrib import admin
from .models import Invoice, InvoiceItem


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1
    readonly_fields = ("line_total",)


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = (
        "invoice_number",
        "patient_name",
        "patient_phone",
        "tenant",
        "subtotal",
        "discount",
        "total_amount",
        "paid_amount",
        "payment_status",
        "created_at",
    )
    list_filter = ("payment_status", "payment_method", "tenant")
    search_fields = ("invoice_number", "patient_name", "patient_phone", "tenant__name")
    readonly_fields = ("subtotal", "total_amount", "created_at", "updated_at")
    inlines = [InvoiceItemInline]


@admin.register(InvoiceItem)
class InvoiceItemAdmin(admin.ModelAdmin):
    list_display = ("invoice", "description", "quantity", "unit_price", "line_total")
    search_fields = ("description", "invoice__invoice_number")