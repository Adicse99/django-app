from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from django.http import HttpResponse
# from invoices.models import Invoice

from num2words import num2words


def generate_invoice_pdf(invoice):

    buffer = BytesIO()

    p = canvas.Canvas(
        buffer,
        pagesize=A4
    )

    width, height = A4

    # ==================================================
    # OUTER BORDER
    # ==================================================

    p.rect(
        20,
        20,
        width - 40,
        height - 40
    )

    # ==================================================
    # LOGO
    # ==================================================

    logo_path = "static/images/smaparka-Logo.png"

    try:
        p.drawImage(
            logo_path,
            455,
            680,
            width=90,
            height=90
        )
    except:
        pass

    # ==================================================
    # HEADER
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        22
    )

    p.drawCentredString(
        width / 2,
        790,
        "SAMPARKA WELFARE TRUST"
    )

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawCentredString(
        width / 2,
        765,
        "De-Addiction - Rehabilitation - Mild Psychological & Lifestyle Disorder"
    )

    p.drawCentredString(
        width / 2,
        750,
        "Treatment - Counseling Center - Oldage Home"
    )

    p.setFont(
        "Helvetica-Oblique",
        10
    )

    p.drawCentredString(
        width / 2,
        735,
        "www.samparkawelfare.org"
    )

    # ==================================================
    # ORGANIZATION DETAILS
    # ==================================================

    p.setFont(
        "Helvetica",
        11
    )

    p.drawString(
        30,
        705,
        "Regd. No. : IV-1984-00058/2022"
    )

    p.drawString(
        30,
        685,
        "Uttarpara, Hooghly"
    )

    p.drawString(
        30,
        665,
        "Helpline : 8697524178 / 9330913586 / 9477653743"
    )

    # ==================================================
    # PATIENT SECTION BORDER
    # ==================================================

    p.line(20, 650, 575, 650)
    p.line(20, 625, 575, 625)
    p.line(20, 600, 575, 600)
    p.line(20, 575, 575, 575)
    p.line(20, 550, 575, 550)
    p.line(20, 525, 575, 525)

    # ==================================================
    # APPLICATION DETAILS
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        25,
        632,
        "Application No :"
    )

    p.drawString(
        400,
        632,
        "Date :"
    )

    p.setFont(
        "Helvetica",
        11
    )

    # p.drawString(
    #     140,
    #     632,
    #     str(invoice.application_no)
    # )

    p.drawString(
        450,
        632,
        invoice.invoice_date.strftime("%d-%m-%Y")
    )

    # ==================================================
    # PATIENT NAME
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        25,
        607,
        "Patient Name :"
    )

    p.drawString(
        400,
        607,
        "DOA :"
    )

    p.setFont(
        "Helvetica",
        11
    )

    p.drawString(
        140,
        607,
        invoice.patient.full_name
    )
    

    if invoice.patient.date_of_admission:
        p.drawString(
            450,
            607,
            invoice.patient.date_of_admission.strftime(
                "%d-%m-%Y"
            )
        )

    # ==================================================
    # RESIDENTIAL CATEGORY
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        25,
        582,
        "Residential Category :"
    )

    p.setFont(
        "Helvetica",
        11
    )

    # p.drawString(
    #     180,
    #     582,
    #     invoice.residential_category or ""
    # )

    # ==================================================
    # FOOD PREFERENCE
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        25,
        557,
        "Food Preference :"
    )

    p.setFont(
        "Helvetica",
        11
    )

    # p.drawString(
    #     180,
    #     557,
    #     invoice.food_preference or ""
    # )

    # ==================================================
    # INVOICE PERIOD
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        25,
        532,
        "Invoice Period :"
    )

    p.drawString(
        350,
        532,
        "Invoice No :"
    )

    p.setFont(
        "Helvetica",
        11
    )

    p.drawString(
        140,
        532,
        str(invoice.invoice_period or "")
    )

    p.drawString(
        450,
        532,
        str(invoice.invoice_no or "")
    )

    # ==================================================
    # PAYMENT INVOICE TITLE
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        14
    )

    p.drawCentredString(
        width / 2,
        505,
        "Payment Invoice"
    )

    # ==================================================
    # TABLE BORDER
    # ==================================================

    table_top = 490
    table_bottom = 180

    p.rect(
        20,
        table_bottom,
        555,
        table_top - table_bottom
    )

    p.line(
        55,
        table_bottom,
        55,
        table_top
    )

    p.line(
        430,
        table_bottom,
        430,
        table_top
    )

    p.line(
        20,
        465,
        575,
        465
    )

    # ==================================================
    # TABLE HEADER
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawCentredString(
        37,
        475,
        "SL"
    )

    p.drawCentredString(
        240,
        475,
        "PARTICULARS"
    )

    p.drawCentredString(
        500,
        475,
        "AMOUNT (Rs.)"
    )

    # ==================================================
    # PARTICULARS
    # ==================================================

    row_y = 445

    total_amount = 0

    particulars = invoice.particulars.all()

    for index, item in enumerate(particulars, start=1):

        p.setFont(
            "Helvetica",
            10
        )

        p.drawString(
            30,
            row_y,
            str(index)
        )

        p.drawString(
            65,
            row_y,
            item.description
        )

        p.drawRightString(
            535,
            row_y,
            f"{item.amount:.2f}"
        )

        total_amount += item.amount

        row_y -= 20

    # ==================================================
    # PREVIOUS PAYMENT DETAILS
    # ==================================================

    p.setFont(
        "Helvetica",
        10
    )

    p.drawString(
        40,
        155,
        f"Previous Payment Date : {invoice.previous_payment_date}"
    )

    p.drawString(
        40,
        135,
        f"Previous Amount Paid : Rs. {invoice.previous_amount_paid}"
    )

    # ==================================================
    # TOTAL CALCULATIONS
    # ==================================================

    due_amount = (
        total_amount
        + invoice.previous_due_amount
        - invoice.amount_received
    )

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawString(
        340,
        160,
        "Previous Due Amount :"
    )

    p.drawRightString(
        535,
        160,
        f"{invoice.previous_due_amount}"
    )

    p.drawString(
        340,
        140,
        "Total Amount :"
    )

    p.drawRightString(
        535,
        140,
        f"{total_amount:.2f}"
    )

    p.drawString(
        340,
        120,
        "Amount Received :"
    )

    p.drawRightString(
        535,
        120,
        f"{invoice.amount_received}"
    )

    p.drawString(
        340,
        100,
        "Due Amount :"
    )

    p.drawRightString(
        535,
        100,
        f"{due_amount:.2f}"
    )

    # ==================================================
    # AMOUNT IN WORDS
    # ==================================================

    try:

        amount_words = num2words(
            int(total_amount),
            lang="en_IN"
        ).title()

    except:

        amount_words = ""

    p.setFont(
        "Helvetica",
        10
    )

    p.drawString(
        30,
        95,
        amount_words + " Only"
    )

    # ==================================================
    # FOOTER
    # ==================================================

    p.setFont(
        "Helvetica",
        10
    )

    p.drawCentredString(
        width / 3,
        35,
        "DONATIONS COVERED & EXEMPTED UNDER THE INCOME TAX ACT 1961"
    )

    p.drawCentredString(
        width / 3,
        22,
        "PAN NO - ABDTS9582M"
    )

    # ==================================================
    # SIGNATURE
    # ==================================================

    p.setFont(
        "Helvetica-Bold",
        11
    )

    p.drawRightString(
        540,
        65,
        "For Samparka Welfare Trust"
    )

    p.drawRightString(
        540,
        25,
        "Collector / Secretary"
    )

    # ==================================================
    # SAVE
    # ==================================================

    p.showPage()
    p.save()

    pdf = buffer.getvalue()

    buffer.close()

    return pdf

# def generate_invoice_pdf(response, invoice):

#     buffer = BytesIO()

#     p = canvas.Canvas(buffer)

#     p.drawString(
#         100,
#         750,
#         "HELLO PDF TEST"
#     )

#     p.save()

#     pdf = buffer.getvalue()

#     buffer.close()

#     return pdf

