from flask import Blueprint, render_template
import sqlite3

profile_bp = Blueprint(
    "profile",
    __name__
)

DB_NAME = "database/smartvision.db"

@profile_bp.route("/student/<int:student_id>")
def student_profile(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            name,
            roll_no,
            photo
        FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    if not student:
        conn.close()
        return "Student Not Found"

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE student_id = ?
    """, (student_id,))

    total_present = cursor.fetchone()[0]

    cursor.execute("""
        SELECT
            date,
            time,
            status
        FROM attendance
        WHERE student_id = ?
        ORDER BY id DESC
    """, (student_id,))

    attendance_records = cursor.fetchall()

    conn.close()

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
    # ==========================
    # Chart Data
    # ==========================

    dates = []
    attendance_values = []

    for row in attendance_records:

        dates.append(row[0])

        if row[2] == "Present":
            attendance_values.append(1)
        else:
            attendance_values.append(0)

    return render_template(
        "student_profile.html",
        student=student,
        total_present=total_present,
        attendance_percentage=attendance_percentage,
        attendance_records=attendance_records,
        risk_level=risk_level,
        ai_status=ai_status,
        dates=dates,
        attendance_values=attendance_values
    )   