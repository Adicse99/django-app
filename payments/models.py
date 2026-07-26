from django.db import models

from patients.models import patients
from invoices.models import Invoice
from django.db.models.signals import post_save
from django.dispatch import receiver

class Payment(models.Model):

    payment_id = models.CharField(
        max_length=30,
        unique=True,
        editable=False
    )

    patient = models.ForeignKey(
        patients,
        on_delete=models.CASCADE
    )

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE
    )

    payment_date = models.DateField(
        auto_now_add=True
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        if not self.payment_id:

            last = Payment.objects.order_by(
                "-id"
            ).first()

            if last:

                number = last.id + 1

            else:

                number = 1

            self.payment_id = (
                f"PAY{number:05d}"
            )

        super().save(*args, **kwargs)

    def __str__(self):

        return self.payment_id


@receiver(
    post_save,
    sender=Payment
)
def update_invoice_due(
        sender,
        instance,
        created,
        **kwargs):

    if created:

        invoice = instance.invoice

        total_paid = sum(

            p.amount

            for p in

            Payment.objects.filter(
                invoice=invoice
            )
        )

        invoice.amount_received = total_paid

        invoice.due_amount = (

            invoice.total_amount
            -
            total_paid

        )

        invoice.save()