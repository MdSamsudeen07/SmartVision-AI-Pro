
from services.face_recognition import start_face_recognition
from flask import Blueprint, render_template, request
import sqlite3
from flask import request

attendance_bp = Blueprint(
    "attendance",
    __name__
)

DB_NAME = "database/smartvision.db"

@attendance_bp.route("/attendance-history")
def attendance_history():

    search = request.args.get("search", "")
    date = request.args.get("date", "")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    query = """
    SELECT
        students.name,
        students.roll_no,
        attendance.date,
        attendance.time,
        attendance.status
    FROM attendance
    JOIN students
    ON attendance.student_id = students.id
    WHERE 1=1
    """

    params = []

    if search:
        query += " AND students.name LIKE ? "
        params.append(f"%{search}%")

    if date:
        query += " AND attendance.date = ? "
        params.append(date)

    query += """
    ORDER BY attendance.date DESC,
             attendance.time DESC
    """

    cursor.execute(query, params)

    records = cursor.fetchall()

    conn.close()

    return render_template(
        "attendance_history.html",
        records=records,
        search=search,
        date=date
    )
@attendance_bp.route("/start-attendance")
def start_attendance():

    start_face_recognition()

    return redirect("/attendance")

@attendance_bp.route("/attendance")
def attendance():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE date = DATE('now')
    """)

    today_count = cursor.fetchone()[0]

    cursor.execute("""
        SELECT
            students.name,
            attendance.time
        FROM attendance
        JOIN students
        ON attendance.student_id = students.id
        WHERE attendance.date = DATE('now')
        ORDER BY attendance.time DESC
        LIMIT 10
    """)

    today_records = cursor.fetchall()

    conn.close()

    return render_template(
        "attendance.html",
        today_count=today_count,
        today_records=today_records
    )
