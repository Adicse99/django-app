from django.contrib import admin
from .models import Invoice, InvoiceParticular, MedicineParticular


class InvoiceParticularInline(admin.TabularInline):
    model = InvoiceParticular
    extra = 1

class MedicineParticularInline(admin.TabularInline):

    model = MedicineParticular
    extra = 1

    readonly_fields = (
        "rate",
        "amount",
    )

class InvoiceAdmin(admin.ModelAdmin):

    inlines = [
        InvoiceParticularInline,
        MedicineParticularInline
    ]

    readonly_fields = (
        "invoice_no",
        "monthly_donation",
        "previous_due_amount",
        "previous_amount_paid",
        "previous_payment_date",

        "medicine_total",
        "particulars_total",

        "total_amount",
        "due_amount",

        "created_at",

    )

    list_display = (
        'invoice_no',
        'patient',
        'invoice_period',
        'invoice_date',
        'total_amount',
        'amount_received',
        'due_amount'
    )

    list_filter = (
        'patient',
        'invoice_period',
        'invoice_date',
    )
    search_fields = (
        "invoice_no",
        "patient__full_name",
    )
admin.site.register(Invoice, InvoiceAdmin)