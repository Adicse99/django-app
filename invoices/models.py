from django.db import models

from patients.models import patients
from medicine.models import Medicine
from services.models import Service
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

    def __str__(self):

        return self.invoice_no
    
class InvoiceParticular(models.Model):

    PARTICULAR_TYPE_CHOICES = (
        ('MEDICINE', 'Medicine'),
        ('SERVICE', 'Service'),
    )

    invoice = models.ForeignKey(
        'Invoice',
        on_delete=models.CASCADE,
        related_name='particulars'
    )
    description = models.CharField(
        max_length=100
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

    # service = models.ForeignKey(
    #     Service,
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

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def save(self, *args, **kwargs):

        # if self.particular_type == 'MEDICINE' and self.medicine:
        #     self.rate = self.medicine.price

        # elif self.particular_type == 'SERVICE' and self.service:
        #     self.rate = self.service.price

        self.amount = self.qty * self.rate

        super().save(*args, **kwargs)

    # def get_particular_name(self):

    #     if self.particular_type == 'MEDICINE':
    #         return self.medicine.name

    #     if self.particular_type == 'SERVICE':
    #         return self.service.name

    #     return "" 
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