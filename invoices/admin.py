from django.contrib import admin
from .models import Invoice, InvoiceParticular


class InvoiceParticularInline(admin.TabularInline):
    model = InvoiceParticular
    extra = 1


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):

    inlines = [
        InvoiceParticularInline
    ]

    readonly_fields = (
        "invoice_no",
    )