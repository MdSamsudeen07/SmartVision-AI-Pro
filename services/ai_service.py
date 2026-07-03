# services/ai_service.py
import sqlite3

DB_NAME = "database/smartvision.db"

def get_risk_predictions():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    print("AI SERVICE DB:", DB_NAME)

    cursor.execute("""
    SELECT
        students.name,
        COUNT(attendance.id)
    FROM students
    LEFT JOIN attendance
    ON students.id = attendance.student_id
    GROUP BY students.id
    """)

    data = cursor.fetchall()
    cursor.execute("""
    SELECT
        students.name,
        COUNT(attendance.id)
    FROM students
    LEFT JOIN attendance
    ON students.id = attendance.student_id
    GROUP BY students.id
    """)

    data = cursor.fetchall()

    print("Student Data:", data)
    
    cursor.execute("""
    SELECT COUNT(*)
    FROM attendance
    """)

    print("Attendance Count:", cursor.fetchone()[0])
    conn.close()

    predictions = []

    for student in data:

        name = student[0]
        attendance_count = student[1]

        percentage = min(attendance_count * 10, 100)

        if percentage < 50:

            risk = "High Risk"

        elif percentage < 75:

            risk = "Medium Risk"

        else:

            risk = "Low Risk"

        predictions.append({
            "name": name,
            "attendance": percentage,
            "risk": risk
        })

    return predictions