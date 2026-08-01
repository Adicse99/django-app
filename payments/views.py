from django.shortcuts import render

from invoices.models import Invoice
from django.http import JsonResponse
from patients.models import patients
from invoices.models import Invoice
from payments.models import Payment
from decimal import Decimal

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4

import os
from python_dotenv import load_dotenv
load_dotenv()

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    Image,
)

from patients.models import patients
from invoices.models import Invoice
from payments.models import Payment

app_name = "payments"
LOGO = "static/images/logo.png"
STAMP = "static/images/stamp.png"
SIGNATURE = "static/images/signature.png"

from decimal import Decimal

from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import get_object_or_404

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4

from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
    Image,
)

from patients.models import patients
from invoices.models import Invoice
from payments.models import Payment

styles = getSampleStyleSheet()

title_style = styles["Heading1"]
title_style.alignment = TA_CENTER
title_style.spaceAfter = 15

heading_style = styles["Heading2"]
heading_style.spaceAfter = 10

normal_style = styles["BodyText"]
normal_style.leading = 18

right_style = styles["BodyText"]
right_style.alignment = TA_RIGHT

center_style = styles["BodyText"]
center_style.alignment = TA_CENTER

COMPANY_NAME = os.get_env("COMPANY_NAME")

COMPANY_ADDRESS = """
Vill: Daluigacha,
P.O.: Kalyan Nagar,
P.S.: Maheshtala,
South 24 Parganas,
West Bengal - 700139
"""

PHONE = "+91 XXXXX XXXXX"

EMAIL = os.get_env("COMPANY_EMAIL")

WEBSITE = os.get_env("COMPANY_URL")

def money(value):

    if value is None:
        value = Decimal("0.00")

    return f"₹ {value:,.2f}"

def hr():

    return Table(

        [[""]],

        colWidths=[520],

        style=[

            ("LINEBELOW", (0, 0), (-1, -1), 1, colors.black)

        ],

    )

def footer(canvas, doc):

    canvas.saveState()

    canvas.setFont(
        "Helvetica",
        9
    )

    canvas.drawString(

        40,

        30,

        COMPANY_NAME

    )

    canvas.drawRightString(

        550,

        30,

        f"Page {doc.page}"

    )

    canvas.restoreState()

def company_header(elements):

    logo = Image(

        str(LOGO),

        width=70,

        height=70

    )

    title = Paragraph(

        f"<b>{COMPANY_NAME}</b>",

        title_style

    )

    address = Paragraph(

        COMPANY_ADDRESS,

        center_style

    )

    phone = Paragraph(

        PHONE,

        center_style

    )

    email = Paragraph(

        EMAIL,

        center_style

    )

    website = Paragraph(

        WEBSITE,

        center_style

    )

    table = Table(

        [

            [

                logo,

                [

                    title,

                    address,

                    phone,

                    email,

                    website,

                ],

            ]

        ],

        colWidths=[80, 430],

    )

    table.setStyle(

        TableStyle(

            [

                ("VALIGN", (0, 0), (-1, -1), "TOP"),

                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),

            ]

        )

    )

    elements.append(table)

    elements.append(Spacer(1, 10))

    elements.append(hr())

    elements.append(Spacer(1, 15))

def patient_information(elements, patient):

    data = [

        [

            "Patient ID",

            patient.patient_id,

            "Admission No",

            patient.admission_no,

        ],

        [

            "Patient Name",

            patient.full_name,

            "Guardian",

            patient.guardian_name,

        ],

        [

            "Date of Admission",

            str(patient.date_of_admission),

            "Monthly Donation",

            money(patient.monthly_donation),

        ],

        [

            "Contact",

            patient.contact_no,

            "Application No",

            # patient.application_no,

        ],

    ]

    table = Table(

        data,

        colWidths=[110, 160, 110, 140],

    )

    table.setStyle(

        TableStyle(

            [

                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

                ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),

                ("BACKGROUND", (2, 0), (2, -1), colors.lightgrey),

                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),

            ]

        )

    )

    elements.append(table)

    elements.append(Spacer(1, 15))

# ============================================================
# LEDGER TABLE
# ============================================================

def add_ledger_table(elements, ledger_rows):

    grand_invoice = Decimal("0.00")
    grand_received = Decimal("0.00")
    grand_due = Decimal("0.00")

    for cycle in ledger_rows:

        # -----------------------------------------------
        # Billing Cycle Heading
        # -----------------------------------------------

        cycle_heading = Paragraph(

            f"""
            <b>
            Billing Cycle :
            {cycle['start_date'].strftime('%d %b %Y')}
            -
            {cycle['end_date'].strftime('%d %b %Y')}
            </b>
            """,

            heading_style

        )

        elements.append(cycle_heading)

        # -----------------------------------------------
        # Table Header
        # -----------------------------------------------

        data = [

            [

                Paragraph("<b>Bill Details</b>", center_style),

                Paragraph("<b>Amount</b>", center_style),

                Paragraph("<b>Payment Details</b>", center_style),

                Paragraph("<b>Received</b>", center_style),

                Paragraph("<b>Pending</b>", center_style),

            ]

        ]

        # -----------------------------------------------
        # Invoice Details
        # -----------------------------------------------

        invoice_total = Decimal("0.00")

        payment_total = Decimal("0.00")

        bill_text = []

        payment_text = []

        # -----------------------------------------------
        # Invoice Loop
        # -----------------------------------------------

        for invoice in cycle["invoices"]:

            bill_text.append(

                Paragraph(

                    f"<b>{invoice.invoice_no}</b>",

                    normal_style

                )

            )

            bill_text.append(

                Paragraph(

                    invoice.invoice_date.strftime("%d-%m-%Y"),

                    normal_style

                )

            )

            bill_text.append(

                Paragraph(

                    f"Monthly Donation : {money(invoice.monthly_donation)}",

                    normal_style

                )

            )

            # ---------------------------------------
            # Particulars
            # ---------------------------------------

            for item in invoice.particulars.all():

                bill_text.append(

                    Paragraph(

                        f"""
                        {item.description}
                        |
                        Qty : {item.qty}
                        |
                        Rate : {money(item.rate)}
                        |
                        Amount : {money(item.amount)}
                        """,

                        normal_style

                    )

                )

            # ---------------------------------------
            # Medicines
            # ---------------------------------------

            for med in invoice.medicine_particulars.all():

                bill_text.append(

                    Paragraph(

                        f"""
                        Medicine :
                        {med.medicine.name}
                        |
                        Qty : {med.quantity}
                        |
                        Rate : {money(med.rate)}
                        |
                        Amount : {money(med.amount)}
                        """,

                        normal_style

                    )

                )

            invoice_total += invoice.total_amount

        # -----------------------------------------------
        # Payments
        # -----------------------------------------------

        for payment in cycle["payments"]:

            payment_text.append(

                Paragraph(

                    f"""
                    {payment.payment_date.strftime('%d-%m-%Y')}
                    <br/>
                    {payment.invoice.invoice_no}
                    <br/>
                    Amount :
                    {money(payment.amount)}
                    """,

                    normal_style

                )

            )

            if payment.remarks:

                payment_text.append(

                    Paragraph(

                        payment.remarks,

                        normal_style

                    )

                )

            payment_total += payment.amount

        running_due = cycle["running_due"]

        data.append(

            [

                bill_text,

                Paragraph(

                    money(invoice_total),

                    right_style

                ),

                payment_text,

                Paragraph(

                    money(payment_total),

                    right_style

                ),

                Paragraph(

                    money(running_due),

                    right_style

                ),

            ]

        )

        # -----------------------------------------------
        # Styling
        # -----------------------------------------------

        table = Table(

            data,

            colWidths=[220, 70, 150, 70, 70]

        )

        table.setStyle(

            TableStyle(

                [

                    ("GRID", (0,0), (-1,-1), 0.5, colors.grey),

                    ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#E8F4FD")),

                    ("VALIGN", (0,0), (-1,-1), "TOP"),

                    ("BOTTOMPADDING", (0,0), (-1,-1), 6),

                    ("TOPPADDING", (0,0), (-1,-1), 6),

                    ("LEFTPADDING", (0,0), (-1,-1), 5),

                    ("RIGHTPADDING", (0,0), (-1,-1), 5),

                ]

            )

        )

        elements.append(table)

        elements.append(Spacer(1, 15))

        grand_invoice += invoice_total
        grand_received += payment_total
        grand_due = running_due

    # ==========================================================
    # GRAND TOTAL
    # ==========================================================

    total_table = Table(

        [

            [

                Paragraph("<b>Grand Invoice</b>", normal_style),

                Paragraph(money(grand_invoice), right_style),

            ],

            [

                Paragraph("<b>Total Received</b>", normal_style),

                Paragraph(money(grand_received), right_style),

            ],

            [

                Paragraph("<b>Outstanding Due</b>", normal_style),

                Paragraph(money(grand_due), right_style),

            ],

        ],

        colWidths=[350,170]

    )

    total_table.setStyle(

        TableStyle(

            [

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("BACKGROUND",(0,0),(-1,-1),colors.beige),

                ("BOTTOMPADDING",(0,0),(-1,-1),8),

                ("TOPPADDING",(0,0),(-1,-1),8),

            ]

        )

    )

    elements.append(total_table)

    elements.append(Spacer(1,25))

# ============================================================
# SIGNATURE & STAMP
# ============================================================

def add_signature(elements):

    elements.append(Spacer(1, 30))

    try:
        stamp = Image(
            str(STAMP),
            width=90,
            height=90
        )
    except Exception:
        stamp = Paragraph("", normal_style)

    try:
        sign = Image(
            str(SIGNATURE),
            width=140,
            height=45
        )
    except Exception:
        sign = Paragraph("", normal_style)

    table = Table(
        [
            [
                "",
                stamp,
                sign,
            ],
            [
                "",
                Paragraph(
                    "<b>Official Stamp</b>",
                    center_style
                ),
                Paragraph(
                    "<b>Authorized Signatory</b>",
                    center_style
                )
            ]
        ],
        colWidths=[220,140,160]
    )

    table.setStyle(
        TableStyle(
            [
                ("ALIGN",(1,0),(-1,-1),"CENTER"),
                ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                ("BOTTOMPADDING",(0,0),(-1,-1),10),
            ]
        )
    )

    elements.append(table)


# ============================================================
# PDF VIEW
# ============================================================



def get_patient_invoices(
        request):

    patient_id = request.GET.get(
        "patient"
    )

    invoices = Invoice.objects.filter(
        patient_id=patient_id
    )

    data = []

    for invoice in invoices:

        data.append({

            "id": invoice.id,

            "invoice_no":
            invoice.invoice_no,

            "due":
            invoice.due_amount

        })

    return JsonResponse(
        data,
        safe=False
    )

from patients.models import patients

from .services import generate_ledger

def ledger_pdf(request, patient_id):

    patient = get_object_or_404(
        patients,
        pk=patient_id
    )

    # -----------------------------------------
    # Fetch invoices
    # -----------------------------------------

    invoices = (
        Invoice.objects
        .filter(patient=patient)
        .prefetch_related(
            "particulars",
            "medicine_particulars__medicine",
        )
        .order_by("invoice_date")
    )

    # -----------------------------------------
    # Fetch payments
    # -----------------------------------------

    payments = (
        Payment.objects
        .filter(patient=patient)
        .select_related("invoice")
        .order_by("payment_date")
    )

    # --------------------------------------------------
    # IMPORTANT
    # --------------------------------------------------
    # Replace this with your LedgerService once you
    # implement it. For now, this assumes you already
    # pass a list of billing-cycle dictionaries in the
    # same structure used by ledger.html.
    # --------------------------------------------------

    try:
        from payments.services import generate_ledger

        ledger = generate_ledger(patient)

        ledger_rows = ledger.rows

        total_invoice = ledger.total_invoice
        total_received = ledger.total_received
        total_due = ledger.total_due

    except Exception:

        # Fallback if LedgerService is not yet available

        ledger_rows = []

        total_invoice = Decimal("0.00")
        total_received = Decimal("0.00")
        total_due = Decimal("0.00")

    # -----------------------------------------
    # Create PDF
    # -----------------------------------------

    response = HttpResponse(
        content_type="application/pdf"
    )

    response[
        "Content-Disposition"
    ] = (
        f'inline; filename="Ledger_{patient.patient_id}.pdf"'
    )

    doc = SimpleDocTemplate(
        response,
        pagesize=A4,
        leftMargin=20,
        rightMargin=20,
        topMargin=25,
        bottomMargin=30,
    )

    elements = []

    # -----------------------------------------
    # Header
    # -----------------------------------------

    company_header(elements)

    # -----------------------------------------
    # Title
    # -----------------------------------------

    elements.append(

        Paragraph(

            "<b>PATIENT LEDGER STATEMENT</b>",

            title_style

        )

    )

    elements.append(Spacer(1,10))

    # -----------------------------------------
    # Patient Info
    # -----------------------------------------

    patient_information(
        elements,
        patient
    )

    # -----------------------------------------
    # Ledger Table
    # -----------------------------------------

    add_ledger_table(
        elements,
        ledger_rows
    )

    # -----------------------------------------
    # Summary
    # -----------------------------------------

    summary = Table(

        [

            [

                Paragraph("<b>Total Invoice</b>", normal_style),

                Paragraph(
                    money(total_invoice),
                    right_style
                )

            ],

            [

                Paragraph("<b>Total Received</b>", normal_style),

                Paragraph(
                    money(total_received),
                    right_style
                )

            ],

            [

                Paragraph("<b>Outstanding Due</b>", normal_style),

                Paragraph(
                    money(total_due),
                    right_style
                )

            ]

        ],

        colWidths=[350,170]

    )

    summary.setStyle(

        TableStyle(

            [

                ("GRID",(0,0),(-1,-1),1,colors.black),

                ("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#FFF8DC")),

                ("BOTTOMPADDING",(0,0),(-1,-1),8),

                ("TOPPADDING",(0,0),(-1,-1),8),

            ]

        )

    )

    elements.append(summary)

    # -----------------------------------------
    # Signature
    # -----------------------------------------

    add_signature(elements)

    # -----------------------------------------
    # Build PDF
    # -----------------------------------------

    doc.build(

        elements,

        onFirstPage=footer,

        onLaterPages=footer,

    )

    return response

def patient_ledger(
        request,
        patient_id):

    patient = patients.objects.get(
        id=patient_id
    )

    ledger_rows = generate_ledger(
        patient
    )

    return render(

        request,

        "payments/ledger.html",

        {

            "patient": patient,

            "ledger_rows": ledger_rows

        }
    )