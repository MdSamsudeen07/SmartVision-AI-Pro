from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from services.camera_service import capture_faces
from models.student import Student
from services.generate_embedding import generate_embedding
import os
from deepface import DeepFace
import sqlite3

DB_NAME = "database/smartvision.db"
student_bp = Blueprint(
    "student",
    __name__
)


@student_bp.route("/students")
def students():

    search = request.args.get("search")

    if search:
        data = Student.search(search)
    else:
        data = Student.get_all()

    import sqlite3

    conn = sqlite3.connect("database/smartvision.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    student_data = []

    for s in data:

        cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE student_id = ?
        """, (s["id"],))

        total = cursor.fetchone()[0]

        percentage = min(total * 10, 100)

        if percentage >= 75:
            status = "Excellent"
        elif percentage >= 50:
            status = "Good"
        else:
            status = "Warning"

        student_data.append({
            "id": s["id"],
            "name": s["name"],
            "roll_no": s["roll_no"],
            "department": s["department"],
            "email": s["email"],
            "photo": s["photo"] if "photo" in s.keys() else None,
            "percentage": percentage,
            "status": status
        })

    conn.close()
    
    return render_template(
        "students.html",
        students=student_data
    )
@student_bp.route("/student/<int:student_id>")
def student_profile(student_id):

    student = Student.get_by_id(student_id)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM attendance
    WHERE student_id = ?
    """, (student_id,))

    total_attendance = cursor.fetchone()[0]

    percentage = min(total_attendance * 10, 100)

    cursor.execute("""
    SELECT date,time,status
    FROM attendance
    WHERE student_id = ?
    ORDER BY id DESC
    LIMIT 20
    """, (student_id,))

    attendance_records = cursor.fetchall()

    # Chart Data
    dates = []
    attendance_values = []

    for row in attendance_records:

        dates.append(row[0])

        if row[2] == "Present":
            attendance_values.append(1)
        else:
            attendance_values.append(0)
        
        if percentage >= 75:
            risk_level = "Low"
            ai_status = "Excellent"

        elif percentage >= 50:
            risk_level = "Medium"
            ai_status = "Good"

        else:
            risk_level = "High"
            ai_status = "Warning"
    conn.close()

    return render_template(
        "student_profile.html",
        student=student,
        attendance_percentage=percentage,
        total_present=total_attendance,
        risk_level=risk_level,
        ai_status=ai_status,
        attendance_records=attendance_records,
        dates=dates,
        attendance_values=attendance_values
    )
@student_bp.route(
    "/add_student",
    methods=["GET", "POST"]
)

def add_student():

    if request.method == "POST":

        conn = None

        try:

            name = request.form["name"]
            roll = request.form["roll"]
            department = request.form["department"]
            email = request.form["email"]

            photo = request.files["photo"]

            photo_filename = photo.filename

            photo.save(
                os.path.join(
                    "static/photos",
                    photo_filename
                )
            )

            conn = sqlite3.connect(DB_NAME)
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO students
            (
                name,
                roll_no,
                department,
                email,
                photo
            )
            VALUES (?, ?, ?, ?, ?)
            """, (
                name,
                roll,
                department,
                email,
                photo_filename
            ))

            student_id = cursor.lastrowid

            embedding = generate_embedding(
                f"static/photos/{photo_filename}"
                
            )

            cursor.execute("""
            UPDATE students
            SET embedding = ?
            WHERE id = ?
            """, (
                embedding,
                student_id
            ))

            conn.commit()

            return redirect("/students")

        except Exception as e:

            print("ERROR:", e)

            return f"Error: {e}"

        finally:

            if conn:
                conn.close()

    return render_template(
        "add_student.html"
    )
@student_bp.route("/capture_face/<int:student_id>")
def capture_face(student_id):

    count = capture_faces(student_id)

    return f"""
    <h2>
    Face Registration Completed
    </h2>

    <p>
    Captured {count} images
    </p>

    <a href='/students'>
    Back
    </a>
    """
@student_bp.route(
    "/edit_student/<int:student_id>",
    methods=["GET", "POST"]
)
def edit_student(student_id):

    if request.method == "POST":

        Student.update(
            student_id,
            request.form["name"],
            request.form["roll"],
            request.form["department"],
            request.form["email"]
        )

        return redirect("/students")

    student = Student.get_by_id(student_id)

    return render_template(
        "edit_student.html",
        student=student
    )

@student_bp.route("/delete_student/<int:student_id>")
def delete_student(student_id):

    Student.delete(student_id)

    return redirect("/students")