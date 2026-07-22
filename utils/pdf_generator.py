# utils/pdf_generator.py

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib.enums import TA_CENTER
from datetime import datetime


def create_pdf(results, filename="PhysioAssist_Report.pdf"):

    doc = SimpleDocTemplate(
        filename,
        pagesize=letter
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    normal_style = styles["BodyText"]

    content = []

    # Title
    content.append(
        Paragraph(
            "PhysioAssist AI Physiotherapy Report",
            title_style
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"Generated Date: {datetime.now().strftime('%d-%m-%Y')}",
            normal_style
        )
    )

    content.append(Spacer(1, 15))


    # Results section
    content.append(
        Paragraph(
            "Exercise Analysis Results",
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 10))


    if isinstance(results, dict):

        for key, value in results.items():

            text = f"{key}: {value}"

            content.append(
                Paragraph(
                    text,
                    normal_style
                )
            )

            content.append(
                Spacer(1, 8)
            )

    else:

        content.append(
            Paragraph(
                str(results),
                normal_style
            )
        )


    content.append(Spacer(1, 20))


    content.append(
        Paragraph(
            "PhysioAssist AI provides exercise tracking and posture analysis support.",
            normal_style
        )
    )


    doc.build(content)

    return filename