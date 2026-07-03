import sqlite3
from datetime import datetime

DB_NAME = "database/smartvision.db"


def get_dashboard_stats():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Total Students
    cursor.execute("""
        SELECT COUNT(*)
        FROM students
    """)
    total_students = cursor.fetchone()[0]

    # Present Today
    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE date = ?
    """, (today,))
    present_today = cursor.fetchone()[0]

    # Attendance Rate
    attendance_rate = 0

    if total_students > 0:
        attendance_rate = round(
            (present_today / total_students) * 100,
            2
        )

    conn.close()

    return {
        "total_students": total_students,
        "present_today": present_today,
        "attendance_rate": attendance_rate
    }
def get_top_students():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            students.name,
            COUNT(attendance.id) as total
        FROM attendance
        JOIN students
        ON students.id = attendance.student_id
        GROUP BY students.id
        ORDER BY total DESC
        LIMIT 5
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_recent_records():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            students.name,
            attendance.date,
            attendance.time,
            attendance.status
        FROM attendance
        INNER JOIN students
        ON students.id = attendance.student_id
        ORDER BY attendance.id DESC
        LIMIT 10
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_monthly_trend():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            substr(date,1,7) as month,
            COUNT(*) as total
        FROM attendance
        GROUP BY month
        ORDER BY month
    """)

    rows = cursor.fetchall()

    conn.close()

    months = []
    attendance_counts = []

    for row in rows:

        months.append(row[0])
        attendance_counts.append(row[1])

    return months, attendance_counts
def get_ai_insights():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        students.id,
        COUNT(attendance.id)
    FROM students
    LEFT JOIN attendance
    ON students.id = attendance.student_id
    GROUP BY students.id
    """)

    data = cursor.fetchall()

    conn.close()

    excellent = 0
    good = 0
    warning = 0

    for student in data:

        percentage = min(student[1] * 10, 100)

        if percentage >= 75:
            excellent += 1

        elif percentage >= 50:
            good += 1

        else:
            warning += 1

    return {
        "excellent": excellent,
        "good": good,
        "warning": warning
    }