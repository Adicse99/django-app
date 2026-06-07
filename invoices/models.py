from django.db import models

from patients.models import patients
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

    invoice_date = models.DateField()

    previous_payment_date = models.DateField(
        null=True,
        blank=True
    )

    previous_amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    previous_due_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    amount_received = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    due_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.invoice_no
    
class InvoiceParticular(models.Model):

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='particulars'
    )

    title = models.CharField(
        max_length=255
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):

        return self.title
    
from django.db.models.signals import (
    post_save,
    post_delete
)

from django.dispatch import receiver
@receiver(
    post_delete,
    sender=InvoiceParticular
)
def delete_invoice_total(
        sender,
        instance,
        **kwargs):

    instance.invoice.calculate_total()
    
def calculate_total(self):

    total = sum(

        item.amount

        for item in

        self.particulars.all()

    )

    self.total_amount = total

    self.due_amount = (
        total
        - self.amount_received
    )

    self.save()