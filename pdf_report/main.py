from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from datetime import datetime

from students import students


def generate_student_report(student):
    filename = f"{student['name']}_report.pdf"

    pdf = SimpleDocTemplate(
        filename,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.darkblue
    )

    elements = []

    elements.append(
        Paragraph("STUDENT PERFORMANCE REPORT", title_style)
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(f"Student Name: {student['name']}", styles["Normal"])
    )

    elements.append(
        Paragraph(f"Roll Number: {student['roll_no']}", styles["Normal"])
    )

    elements.append(
        Paragraph(
            f"Generated On: {datetime.now().strftime('%d-%m-%Y')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    table_data = [["Subject", "Marks"]]

    total = 0

    for subject, marks in student["marks"].items():
        table_data.append([subject, marks])
        total += marks

    maximum = len(student["marks"]) * 100
    percentage = (total / maximum) * 100
    result = "PASS" if percentage >= 40 else "FAIL"

    table_data.append(["Total", total])
    table_data.append(["Percentage", f"{percentage:.2f}%"])
    table_data.append(["Result", result])

    table = Table(table_data, colWidths=[200, 150])

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 10),
        ])
    )

    elements.append(table)

    pdf.build(elements)

    print(f"PDF generated successfully: {filename}")


if __name__ == "__main__":
    for student in students:
        generate_student_report(student)