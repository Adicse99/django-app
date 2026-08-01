from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from django.http import HttpResponse
# from invoices.models import Invoice

from num2words import num2words
import os
from python_dotenv import load_dotenv

load_dotenv()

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

    logo_path = "static/images/logo.png"
    stamp_path = "static/images/stamp.png"
    signature_path = "static/images/signature.png"
    try:
        p.drawImage(
            logo_path,
            455,
            660,
            width=100,
            height=100
        )
        p.drawImage(
            stamp_path,
            250,      # X Position
            60,       # Y Position
            width=100,
            height=100,
            preserveAspectRatio=True,
            mask='auto'
        )
        p.drawImage(
            signature_path,
            430,
            30,
            width=120,
            height=50,
            preserveAspectRatio=True,
            mask='auto'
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
        os.get_env("COMPANY_NAME")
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
        "www.mydempinvoiceapp.org"
    )
    p.drawCentredString(
        width / 2,
        720,
        "CLINICAL ESTABLISHMENT & MENTAL HEALTH CERTIFIED"
    )

    # ==================================================
    # ORGANIZATION DETAILS
    # ==================================================

    p.setFont(
        "Helvetica",
        11
    )

    # p.drawString(
    #     30,
    #     725,
    #     "CE Lisence No. : 33846533"
    # )

    p.drawString(
        30,
        705,
        "PAN No. : ABDTS9582M"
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

    p.drawString(
        140,
        632,
        str(invoice.patient.patient_id)
    )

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

    p.drawString(
        180,
        582,
        invoice.patient.accommodation_type or ""
    )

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
        350,
        table_bottom,
        350,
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
        380,
        475,
        "QTY"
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

    sl = 1

    # ==========================================
    # MONTHLY DONATION
    # ==========================================

    p.setFont(
        "Helvetica",
        10
    )

    p.drawString(
        30,
        row_y,
        str(sl)
    )

    p.drawString(
        65,
        row_y,
        "Residential (Monthly)"
    )

    p.drawRightString(
        535,
        row_y,
        f"{invoice.patient.monthly_donation:.2f}"
    )

    total_amount += invoice.patient.monthly_donation

    row_y -= 12
    sl += 1


    # ==========================================
    # NORMAL PARTICULARS
    # ==========================================

    for item in invoice.particulars.all():

        if row_y < 220:
            break

        p.setFont(
            "Helvetica",
            10
        )

        p.drawString(
            30,
            row_y,
            str(sl)
        )

        p.drawString(
            65,
            row_y,
            item.description
        )

        p.drawString(
            380,
            row_y,
            str(item.qty)
        )

        p.drawRightString(
            535,
            row_y,
            f"{item.amount:.2f}"
        )

        total_amount += item.amount

        row_y -= 12
        sl += 1


    # ==========================================
    # MEDICINE PARTICULAR HEADER
    # ==========================================

    if invoice.medicine_particulars.exists():

        if row_y > 230:

            p.setFont(
                "Helvetica-Bold",
                10
            )

            p.drawString(
                65,
                row_y,
                "Medicine Particulars"
            )

            row_y -= 12


    # ==========================================
    # MEDICINE PARTICULARS
    # ==========================================

    for medicine in invoice.medicine_particulars.all():

        if row_y < 220:
            break

        p.setFont(
            "Helvetica",
            10
        )

        p.drawString(
            30,
            row_y,
            str(sl)
        )

        p.drawString(
            65,
            row_y,
            medicine.medicine.name
        )

        p.drawString(
            380,
            row_y,
            str(medicine.quantity)
        )

        p.drawRightString(
            535,
            row_y,
            f"{medicine.amount:.2f}"
        )

        total_amount += medicine.amount

        row_y -= 12
        sl += 1

    # ==================================================
    # PREVIOUS PAYMENT DETAILS
    # ==================================================

    p.setFont(
        "Helvetica",
        10
    )

    prev_date = ""

    if invoice.previous_payment_date:
        prev_date = invoice.previous_payment_date.strftime(
            "%d-%m-%Y"
        )

    p.drawString(
        40,
        155,
        f"Previous Payment Date : {invoice.previous_payment_date}"
    )

    p.drawString(
        40,
        135,
        f"Previous Amount Paid : Rs. {round(float(invoice.previous_amount_paid))}"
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
        f"{round(float(invoice.previous_due_amount))}"
    )

    p.drawString(
        340,
        140,
        "Total Amount :"
    )

    p.drawRightString(
        535,
        140,
        f"{round(float(total_amount)):.2f}"
    )

    p.drawString(
        340,
        120,
        "Amount Received :"
    )

    p.drawRightString(
        535,
        120,
        f"{round(float(invoice.amount_received))}"
    )

    p.drawString(
        340,
        100,
        "Due Amount :"
    )

    p.drawRightString(
        535,
        100,
        f"{round(float(due_amount)):.2f}"
    )

    # ==================================================
    # AMOUNT IN WORDS
    # ==================================================

    try:

        amount_words = num2words(
            round(float(total_amount)),
            lang="en_IN"
        ).title()

    except:

        amount_words = ""

    p.setFont(
        "Helvetica",
        10
    )

    p.drawString(
        40,
        120,
        amount_words + " Only"
    )

    # ==================================================
    # FOOTER
    # ==================================================

    p.setFont(
        "Helvetica",
        10
    )
    p.drawString(
        110,
        80,
        f"Name - {os.get_env("COMPANY_NAME")}"
    )
    p.drawString(
        110,
        65,
        "Bank Name - Axis Bank, Bhadrakali Branch"
    )
    p.drawString(
        110,
        50,
        "Account No - 925020033666572"
    )
    p.drawString(
        110,
        35,
        "IFSC - UTIB0004072"
    )

    # ==================================================
    # QR Code
    # ==================================================

    QR_path = "static/images/QR.jpeg"
    try:
        p.drawImage(
            QR_path,
            30,
            35,
            width=70,
            height=70
        )
        
    except:
        pass
    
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
        f"For {os.get_env("COMPANY_NAME")}"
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

