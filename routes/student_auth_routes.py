from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import session
import sqlite3

student_auth_bp = Blueprint(
    "student_auth",
    __name__
)

DB_NAME = "database/smartvision.db"


@student_auth_bp.route(
    "/student-login",
    methods=["GET", "POST"]
)
def student_login():

    if request.method == "POST":

        roll_no = request.form["roll_no"]
        password = request.form["password"]

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM students
            WHERE roll_no=?
            AND password=?
            """,
            (roll_no, password)
        )

        student = cursor.fetchone()

        conn.close()

        if student:

            session["student_id"] = student[0]

            return redirect(
                f"/student/{student[0]}"
            )

        return "Invalid Login"

    return render_template(
        "student_login.html"
    )