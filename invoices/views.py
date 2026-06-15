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
        "patient"
    ).order_by("-invoice_date")

    search = request.GET.get(
        "search",
        ""
    )

    if search:

        invoices = invoices.filter(
            patient__full_name__icontains=search
        )

    return render(
        request,
        "invoices/invoice_list.html",
        {
            "invoices": invoices,
            "search": search,
        }
    )

def invoice_pdf(request, pk):
    try:
        invoice = Invoice.objects.get(pk=pk)

        pdf = generate_invoice_pdf(invoice)

        print(type(pdf))
        print(len(pdf))

        response = HttpResponse(
            pdf,
            content_type="application/pdf"
        )

        response["Content-Disposition"] = (
            f'inline; filename="{invoice.patient}_{invoice.patient.full_name}_{invoice.invoice_no}.pdf"'
        )

        return response

    except Exception as e:
        import traceback

        traceback.print_exc()

        return HttpResponse(
            f"PDF ERROR: {str(e)}",
            status=500
        )