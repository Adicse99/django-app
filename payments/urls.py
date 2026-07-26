from django.urls import path

from . import views

urlpatterns = [

    # path(
    #     "ajax/invoices/",
    #     views.get_patient_invoices,
    #     name="get_patient_invoices",
    # ),

    # path(
    #     "ajax/invoice-details/",
    #     views.invoice_details_ajax,
    #     name="invoice_details_ajax",
    # ),

    # path(
    #     "",
    #     views.payment_list,
    #     name="payment_list",
    # )
    path(
        "ledger/<int:patient_id>/",
        views.patient_ledger,
        name="patient_ledger",
    ),
    path(
        'ledger/<int:patient_id>/pdf/',
        views.ledger_pdf,
        name='ledger_pdf'
    ),

]