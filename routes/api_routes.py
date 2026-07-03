from flask import Blueprint, jsonify
from database.db import get_connection

api_bp = Blueprint("api", __name__)
@api_bp.route("/api/students")
def get_students():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, roll_no, photo
        FROM students
    """)

    students = cursor.fetchall()

    data = []

    for s in students:

        data.append({
            "id": s[0],
            "name": s[1],
            "roll_no": s[2],
            "photo": s[3]
        })

    conn.close()

    return jsonify(data)