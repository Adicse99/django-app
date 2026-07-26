from django.db import models

from patients.models import patients
from medicine.models import Medicine
from services.models import Service
from decimal import Decimal
from django.db.models import Sum

# Create your models here.
class Invoice(models.Model):

    invoice_no = models.CharField(
        max_length=50,
        unique=True
    )

    patient = models.ForeignKey(
        patients,
        on_delete=models.CASCADE
    )

    invoice_period = models.CharField(
        max_length=100
    )

    # admission_no = models.CharField(
    #     max_length=100
    # )

    invoice_date = models.DateField()

    # previous_payment_date = models.DateField(
    #     null=True,
    #     blank=True
    # )

    # previous_amount_paid = models.DecimalField(
    #     max_digits=10,
    #     decimal_places=2,
    #     default=0
    # )

    # previous_due_amount = models.DecimalField(
    #     max_digits=10,
    #     decimal_places=2,
    #     default=0
    # )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    amount_received = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        editable=False
    )

    due_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        if not self.invoice_no:

            last = Invoice.objects.order_by(
                "-id"
            ).first()

            if last:
                number = last.id + 1
            else:
                number = 1

            self.invoice_no = f"INV{number:05d}"

        super().save(*args, **kwargs)

        calculated_total = (
            self.patient.monthly_donation
            + self.particulars_total
            + self.medicine_total
        )

        self.total_amount = calculated_total

        self.due_amount = (
            calculated_total
            + self.previous_due_amount
            - self.amount_received
        )

        Invoice.objects.filter(
            pk=self.pk
        ).update(
            total_amount=self.total_amount,
            due_amount=self.due_amount
        )
    
    # ==========================================
    # PREVIOUS INVOICE
    # ==========================================

    @property
    def previous_invoice(self):

        return (
            Invoice.objects
            .filter(patient=self.patient)
            .exclude(pk=self.pk)
            .order_by("-invoice_date")
            .first()
        )

    # ==========================================
    # PREVIOUS DUE
    # ==========================================

    @property
    def previous_due_amount(self):

        previous = self.previous_invoice

        if previous:
            return previous.due_amount

        return Decimal("0.00")

    # ==========================================
    # PREVIOUS AMOUNT PAID
    # ==========================================

    @property
    def previous_amount_paid(self):

        previous = self.previous_invoice

        if previous:
            return previous.amount_received

        return Decimal("0.00")

    # ==========================================
    # PREVIOUS PAYMENT DATE
    # ==========================================

    @property
    def previous_payment_date(self):

        previous = self.previous_invoice

        if previous:
            return previous.invoice_date

        return None

    # ==========================================
    # MONTHLY DONATION
    # ==========================================

    @property
    def monthly_donation(self):

        return self.patient.monthly_donation


    # ==========================================
    # PARTICULAR TOTAL
    # ==========================================

    @property
    def particulars_total(self):

        total = self.particulars.aggregate(
            total=Sum("amount")
        )["total"]

        return total or Decimal("0.00")

    @property
    def medicine_total(self):

        total = 0

        for item in self.medicine_particulars.all():
            total += item.amount

        return total

    def calculate_totals(self):

        total = (
            self.patient.monthly_donation
            + self.particulars_total
            + self.medicine_total
        )

        self.total_amount = total

        self.due_amount = (
            total
            + self.previous_due_amount
            - self.amount_received
        )

        Invoice.objects.filter(
            pk=self.pk
        ).update(
            total_amount=self.total_amount,
            due_amount=self.due_amount
        )

    def __str__(self):
        st = f"{self.invoice_no}_{self.patient}_{self.invoice_period}"
        return st
    
class InvoiceParticular(models.Model):

    PARTICULAR_TYPE_CHOICES = (
        ('Rescue Charge', 'Rescue Charge'),
        ('Admission Fees', 'Admission Fees'),
        ('Diagnostic & Pathology', 'Diagnostic & Pathology'),
        ('Previous Pending Due', 'Previous Pending Due'),
        ('Bed Charges', 'Bed Charges'),
        ('General Physician Consultation', 'General Physician Consultation'),
        ('Psychiatrist Doctor Consultation', 'Psychiatrist Doctor Consultation'),
        ('Psychologist Consultation', 'Psychologist Consultation'),
        ('Peer SUD Counselor Consultation', 'Peer SUD Counselor Consultation'),
        ('Detoxification Medication', 'Detoxification Medication'),
        ('General Medicine', 'General Medicine'),
        ('Psychiatric Medication', 'Psychiatric Medication'),
        ('Psychometric Test', 'Psychometric Test'),
        ('Therapist', 'Therapist'),
        ('Attendant (24 x 7)', 'Attendant (24 x 7)'),
        ('Toiletries', 'Toiletries'),
        ('Personal Expense', 'Personal Expense'),
        ('Miscellaneous', 'Miscellaneous'),

    )

    invoice = models.ForeignKey(
        'Invoice',
        on_delete=models.CASCADE,
        related_name='particulars'
    )
    description = models.CharField(
        max_length=100,
        choices=PARTICULAR_TYPE_CHOICES
    )

    # particular_type = models.CharField(
    #     max_length=20,
    #     choices=PARTICULAR_TYPE_CHOICES
    # )

    # medicine = models.ForeignKey(
    #     Medicine,
    #     on_delete=models.SET_NULL,
    #     null=True,
    #     blank=True
    # )

    qty = models.PositiveIntegerField(default=1)

    rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def save(self, *args, **kwargs):
        self.amount = self.qty * self.rate
        discount_price = (self.amount * self.discount) / 100
        self.amount = self.amount - discount_price

        super().save(*args, **kwargs)

class MedicineParticular(models.Model):

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="medicine_particulars"
    )

    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    def save(self, *args, **kwargs):

        self.rate = self.medicine.price

        self.amount = (
            self.quantity * self.rate
        )

        discount_price = (self.amount * self.discount) / 100
        self.amount = self.amount - discount_price

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.medicine.name}"
    
from django.db.models.signals import (
    post_save,
    post_delete
)

from django.dispatch import receiver
@receiver(post_save, sender=InvoiceParticular)
@receiver(post_delete, sender=InvoiceParticular)
def update_invoice_particular(
    sender,
    instance,
    **kwargs
):
    instance.invoice.calculate_totals()


@receiver(post_save, sender=MedicineParticular)
@receiver(post_delete, sender=MedicineParticular)
def update_invoice_medicine(
    sender,
    instance,
    **kwargs
):
    instance.invoice.calculate_totals()