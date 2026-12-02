from decimal import Decimal
from django.db import models


class Invoice(models.Model):
    class PaymentStatus(models.TextChoices):
        UNPAID = "UNPAID", "Unpaid"
        PARTIAL = "PARTIAL", "Partially Paid"
        PAID = "PAID", "Paid"
        REFUNDED = "REFUNDED", "Refunded"

    class PaymentMethod(models.TextChoices):
        CASH = "CASH", "Cash"
        BKASH = "BKASH", "bKash"
        NAGAD = "NAGAD", "Nagad"
        CARD = "CARD", "Card"
        BANK = "BANK", "Bank Transfer"

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="invoices",
    )
    appointment = models.ForeignKey(
        "appointments.Appointment",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="invoices",
    )
    invoice_number = models.CharField(max_length=60, unique=True)
    patient_name = models.CharField(max_length=180)
    patient_phone = models.CharField(max_length=20)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    paid_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.CASH,
    )
    payment_status = models.CharField(
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.UNPAID,
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    @property
    def due_amount(self):
        due = self.total_amount - self.paid_amount
        return due if due > Decimal("0.00") else Decimal("0.00")

    def recalculate_totals(self, save=True):
        items_sum = sum(
            (item.line_total for item in self.items.all()),
            Decimal("0.00"),
        )
        self.subtotal = items_sum
        calculated_total = self.subtotal - (self.discount or Decimal("0.00"))
        self.total_amount = calculated_total if calculated_total > Decimal("0.00") else Decimal("0.00")

        if self.paid_amount <= Decimal("0.00"):
            self.payment_status = self.PaymentStatus.UNPAID
        elif self.paid_amount < self.total_amount:
            self.payment_status = self.PaymentStatus.PARTIAL
        else:
            self.payment_status = self.PaymentStatus.PAID

        if save:
            self.save(update_fields=["subtotal", "total_amount", "payment_status", "updated_at"])

    def __str__(self):
        return f"{self.invoice_number} - {self.patient_name} ({self.total_amount} BDT)"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="items",
    )
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    line_total = models.DecimalField(max_digits=10, decimal_places=2, editable=False)

    def save(self, *args, **kwargs):
        self.line_total = Decimal(self.quantity) * (self.unit_price or Decimal("0.00"))
        super().save(*args, **kwargs)
        self.invoice.recalculate_totals(save=True)

    def delete(self, *args, **kwargs):
        invoice = self.invoice
        super().delete(*args, **kwargs)
        invoice.recalculate_totals(save=True)

    def __str__(self):
        return f"{self.description} x{self.quantity} ({self.line_total})"