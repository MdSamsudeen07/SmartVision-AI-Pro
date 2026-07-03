from flask import Blueprint, render_template, session, redirect, jsonify
from services.ai_service import get_risk_predictions
import sqlite3
from services.dashboard_service import (
    get_dashboard_stats,
    get_top_students,
    get_recent_records,
    get_monthly_trend,
    get_ai_insights
)
from datetime import datetime
from services.dashboard_service import get_dashboard_stats
dashboard_bp = Blueprint(
    "dashboard",
    __name__
)

DB_NAME = "database/smartvision.db"

@dashboard_bp.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect("/admin/login")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    stats = get_dashboard_stats()

    total_students = stats["total_students"]
    present_today = stats["present_today"]
    attendance_rate = stats["attendance_rate"]


    # ==================================
    # RECENT RECORDS
    # ==================================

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

    top_students = get_top_students()

    # Attendance Records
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
    records = get_recent_records()
    # Total Attendance

    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
    """)

    total_attendance = cursor.fetchone()[0]
    cursor.execute("""
    SELECT COUNT(*)
    FROM intruders
    """)

    intruder_count = cursor.fetchone()[0]
    # ==========================
    # MONTHLY ATTENDANCE TREND
    # ==========================

    cursor.execute("""
    SELECT
        substr(date, 1, 7) as month,
        COUNT(*) as total
    FROM attendance
    GROUP BY month
    ORDER BY month
    """)

    monthly_data = cursor.fetchall()

    months, attendance_counts = get_monthly_trend()
    for row in monthly_data:
        months.append(row[0])
        attendance_counts.append(row[1])
        # Attendance Rate

    if total_students > 0:
        attendance_rate = round(
            (total_attendance / total_students),
                2
            )
    else:
        attendance_rate = 0
            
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

    excellent_count = 0
    good_count = 0
    warning_count = 0

    for student in data:

        attendance_percentage = min(
            student[1] * 10,
            100
        )

        if attendance_percentage >= 75:
            excellent_count += 1

        elif attendance_percentage >= 50:
            good_count += 1

        else:
            warning_count += 1

    return render_template(
    "dashboard.html",
    total_students=total_students,
    present_today=present_today,
    attendance_rate=attendance_rate,
    intruder_count=intruder_count,
    records=records,
    excellent_count=excellent_count,
    good_count=good_count,
    months=months,
    attendance_counts=attendance_counts,
    warning_count=warning_count,
    top_students=top_students
)
@dashboard_bp.route("/api/dashboard")
def dashboard_api():

    stats = get_dashboard_stats()
    insights = get_ai_insights()

    return jsonify({

        "total_students":
        stats["total_students"],

        "present_today":
        stats["present_today"],

        "attendance_rate":
        stats["attendance_rate"],

        "excellent_students":
        insights["excellent"],

        "good_students":
        insights["good"],

        "warning_students":
        insights["warning"]

    })
@dashboard_bp.route("/api/risk-predictions")
def risk_predictions():

    return jsonify(
        get_risk_predictions()
    )