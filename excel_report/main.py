
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter
from datetime import datetime

from students import students


def generate_excel_report():

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Student Performance"

    # Report title
    sheet.merge_cells("A1:H1")
    sheet["A1"] = "STUDENT PERFORMANCE REPORT"

    sheet["A1"].font = Font(
        size=16,
        bold=True,
        color="FFFFFF"
    )

    sheet["A1"].fill = PatternFill(
        "solid",
        fgColor="1F4E78"
    )

    sheet["A1"].alignment = Alignment(
        horizontal="center"
    )

    # Report generation date
    sheet["A2"] = "Generated On:"
    sheet["B2"] = datetime.now().strftime("%d-%m-%Y")

    # Column headings
    headers = [
        "Roll No",
        "Student Name",
        "Python",
        "Django",
        "SQL",
        "Total",
        "Percentage",
        "Result"
    ]

    header_row = 4

    for column, heading in enumerate(headers, start=1):
        cell = sheet.cell(
            row=header_row,
            column=column,
            value=heading
        )

        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="4472C4")
        cell.alignment = Alignment(horizontal="center")

    # Student records
    for row_number, student in enumerate(students, start=5):

        marks = student["marks"]

        total = sum(marks.values())
        maximum = len(marks) * 100
        percentage = (total / maximum) * 100

        result = "PASS" if percentage >= 40 else "FAIL"

        row_data = [
            student["roll_no"],
            student["name"],
            marks["Python"],
            marks["Django"],
            marks["SQL"],
            total,
            round(percentage, 2),
            result
        ]

        for column, value in enumerate(row_data, start=1):
            cell = sheet.cell(
                row=row_number,
                column=column,
                value=value
            )

            cell.alignment = Alignment(
                horizontal="center"
            )

    # Add borders
    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    for row in sheet.iter_rows(
        min_row=header_row,
        max_row=sheet.max_row,
        min_col=1,
        max_col=8
    ):
        for cell in row:
            cell.border = thin_border

    # Highlight results
    for row in range(5, sheet.max_row + 1):
        result_cell = sheet.cell(row=row, column=8)

        if result_cell.value == "PASS":
            result_cell.font = Font(
                bold=True,
                color="008000"
            )
        else:
            result_cell.font = Font(
                bold=True,
                color="FF0000"
            )

    # Adjust column widths
    for column in range(1, 9):
        sheet.column_dimensions[
            get_column_letter(column)
        ].width = 18

    # Freeze headings
    sheet.freeze_panes = "A5"

    # Save Excel file
    filename = "Student_Performance_Report.xlsx"
    workbook.save(filename)

    print("Excel report generated successfully!")
    print(f"File saved: {filename}")


if __name__ == "__main__":
    generate_excel_report()
