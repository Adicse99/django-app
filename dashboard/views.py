from django.shortcuts import render

from django.contrib.auth.decorators import login_required

from patients.models import patients

from medicine.models import Medicine

from invoices.models import Invoice
# Create your views here.

@login_required
def dashboard(request):

    context = {

        "patients_count":
        patients.objects.count(),

        "medicines_count":
        Medicine.objects.count(),

        "invoice_count":
        Invoice.objects.count(),

        "recent_invoices":
        Invoice.objects.order_by(
            "-id"
        )[:10]

    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )