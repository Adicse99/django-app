from reportlab.platypus import (
    SimpleDocTemplate,
    Spacer,
    Paragraph,
    Table,
    TableStyle
)

from reportlab.lib import colors

from reportlab.lib.styles import getSampleStyleSheet
from num2words import num2words

styles = getSampleStyleSheet()

def generate_invoice_pdf(
        response,
        invoice):

    pdf = SimpleDocTemplate(
        response
    )

    elements = []
    elements.append(

        Paragraph(

            "<b>SAMPARKA WELFARE TRUST</b>",

            styles['Title']

        )
    )

    elements.append(
        Paragraph(

            "Registration No: IV-190300554",

            styles['Normal']
        )
    )
    elements.append(
        Paragraph(

            "Hooghly, West Bengal",

            styles['Normal']
        )
    )
    elements.append(
        Spacer(
            1,
            10
        )
    )
    patient_data = [

        # [
        #     "Application No",
        #     invoice.patient.application_no
        # ],

        [
            "Patient Name",
            invoice.patient.name
        ],

        # [
        #     "DOA",
        #     str(
        #         invoice.patient.doa
        #     )
        # ],

        [
            "Invoice No",
            invoice.invoice_no
        ],

        [
            "Invoice Period",
            invoice.invoice_period
        ]

    ]
    table = Table(
        patient_data,
        colWidths=[150,300]
    )

    elements.append(
        table
    )
    data = [

        [
            "Particulars",
            "Amount"
        ]
    ]
    for item in invoice.particulars.all():

        data.append(
            [
                item.title,
                str(item.amount)
            ]
        )
        data.append(
            [
                "TOTAL",
                str(
                    invoice.total_amount
                )
            ]
        )
        table = Table(
            data,
            colWidths=[350,100]
        )
        table.setStyle(
            TableStyle([

                (
                    'GRID',
                    (0,0),
                    (-1,-1),
                    1,
                    colors.black
                ),

                (
                    'BACKGROUND',
                    (0,0),
                    (-1,0),
                    colors.lightgrey
                )

            ])
        )
        elements.append(
            Spacer(
                1,
                20
            )
        )

        elements.append(
            table
        )
        amount_words = num2words(
            invoice.total_amount,
            lang='en_IN'
        )
        elements.append(
            Paragraph(

                f"Amount In Words: {amount_words}",

                styles['Normal']

            )
        )
        
        footer_data = [
            [
                "Amount Received",
                invoice.amount_received
            ],

            [
                "Previous Due",
                invoice.previous_due_amount
            ],

            [
                "Current Due",
                invoice.due_amount
            ]
        ]
        footer_table = Table(
            footer_data,
            colWidths=[200,150]
        )

        elements.append(
            Spacer(
                1,
                20
            )
        )

        elements.append(
            footer_table
        )
        elements.append(
            Spacer(
                1,
                40
            )
        )
        elements.append(
            Paragraph(

                "Authorized Signature",

                styles['Normal']
            )
        )
        pdf.build(elements)