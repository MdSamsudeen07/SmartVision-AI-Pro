from flask import Blueprint
from flask import send_file
import sqlite3
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet

report_bp = Blueprint(
    "report",
    __name__
)

DB_NAME = "database/smartvision.db"


@report_bp.route("/report/<int:student_id>")
def generate_report(student_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        name,
        roll_no
    FROM students
    WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    if not student:
        return "Student Not Found"

    cursor.execute("""
    SELECT COUNT(*)
    FROM attendance
    WHERE student_id = ?
    """, (student_id,))

    total_present = cursor.fetchone()[0]

    attendance_percentage = min(
        total_present * 10,
        100
    )

    if attendance_percentage >= 75:
        risk_level = "Low"
        ai_status = "Excellent"

    elif attendance_percentage >= 50:
        risk_level = "Medium"
        ai_status = "Good"

    else:
        risk_level = "High"
        ai_status = "Warning"

    pdf_file = f"student_{student_id}.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "SmartVision AI Student Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Name: {student[0]}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Roll No: {student[1]}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Attendance: {attendance_percentage}%",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Risk Level: {risk_level}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"AI Status: {ai_status}",
            styles["Normal"]
        )
    )

    doc.build(elements)

    conn.close()

    return send_file(
        pdf_file,
        as_attachment=True
    )