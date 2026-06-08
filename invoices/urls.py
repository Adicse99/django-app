from django.urls import path

from .views import (
    invoice_list,
    invoice_pdf,
    get_rate
)

urlpatterns = [

    path(
        '',
        invoice_list,
        name='invoice_list'
    ),
    path(
        '<int:pk>/pdf/',
        invoice_pdf,
        name='invoice_pdf'
    ),
    path(
        'ajax/get-rate/',
        get_rate,
        name='get_rate'
    ),

]