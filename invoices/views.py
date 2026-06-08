from django.shortcuts import render

from django.contrib.auth.decorators import login_required

from .models import Invoice
from django.http import HttpResponse

from .pdf import generate_invoice_pdf
from django.http import JsonResponse
from medicine.models import Medicine
from services.models import Service

def get_rate(request):

    item_type = request.GET.get('type')
    item_id = request.GET.get('id')

    rate = 0

    if item_type == 'MEDICINE':
        rate = Medicine.objects.get(id=item_id).price

    elif item_type == 'SERVICE':
        rate = Service.objects.get(id=item_id).price

    return JsonResponse({
        'rate': float(rate)
    })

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