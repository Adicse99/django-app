from datetime import date


def get_cycle_range(
        year,
        month):

    start_date = date(
        year,
        month,
        16
    )

    if month == 12:

        end_date = date(
            year + 1,
            1,
            15
        )

    else:

        end_date = date(
            year,
            month + 1,
            15
        )

    return (
        start_date,
        end_date
    )

from invoices.models import Invoice
from payments.models import Payment


def generate_ledger(
        patient):

    rows = []

    running_due = 0

    invoices = Invoice.objects.filter(
        patient=patient
    ).order_by(
        "invoice_date"
    )

    for invoice in invoices:

        cycle_start = invoice.invoice_date

        cycle_end = invoice.invoice_date

        bill_amount = invoice.total_amount

        payments = Payment.objects.filter(

            patient=patient,

            payment_date__gte=cycle_start,

            payment_date__lte=cycle_end

        )

        payment_total = sum(

            p.amount

            for p in payments

        )

        running_due = (

            running_due

            + bill_amount

            - payment_total

        )

        rows.append({

            "invoice": invoice,

            "bill_amount": bill_amount,

            "payments": payments,

            "payment_total":
            payment_total,

            "running_due":
            running_due

        })

    return rows