from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "payment_id",
        "patient",
        "invoice",
        "payment_date",
        "amount",
    )

    list_filter = (
        "payment_date",
    )

    # search_fields = (
    #     "payment_id",
    #     "patient__full_name",
    #     "patient__application_no",
    #     "patient__admission_no",
    #     "invoice__invoice_no",
    # )

    autocomplete_fields = (
        "patient",
        "invoice",
    )

    readonly_fields = (
        "payment_id",
        "payment_date",
        "created_at",
    )

    ordering = (
        "-payment_date",
        "-id",
    )

    fieldsets = (
        (
            "Payment Information",
            {
                "fields": (
                    "payment_id",
                    "patient",
                    "invoice",
                    "amount",
                    "remarks",
                )
            },
        ),
        (
            "System Information",
            {
                "fields": (
                    "payment_date",
                    "created_at",
                )
            },
        ),
    )