from django.shortcuts import render

from django.contrib.auth.decorators import login_required

from .models import Invoice
from django.http import HttpResponse

from .pdf import generate_invoice_pdf

@login_required
def invoice_list(request):

    invoices = Invoice.objects.select_related(
        'patient'
    ).all()

    return render(
        request,
        'invoices/invoice_list.html',
        {
            'invoices': invoices
        }
    )

def invoice_pdf(
        request,
        pk):

    invoice = Invoice.objects.get(
        id=pk
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response[
        'Content-Disposition'
    ] = (

        f'attachment; '

        f'filename="{invoice.invoice_no}.pdf"'

    )

    generate_invoice_pdf(
        response,
        invoice
    )

    return response