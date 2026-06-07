from django.contrib import admin

from .models import Invoice
from .models import InvoiceParticular

class InvoiceParticularInline(
    admin.TabularInline
):

    model = InvoiceParticular

    extra = 5

@admin.register(Invoice)
class InvoiceAdmin(
    admin.ModelAdmin
):

    list_display = (
        'invoice_no',
        'patient',
        'invoice_date',
        'total_amount'
    )

    inlines = [
        InvoiceParticularInline
    ]