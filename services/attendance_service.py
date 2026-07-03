from flask import Blueprint
from services.face_recognition import start_face_recognition

attendance_bp = Blueprint(
    "attendance",
    __name__
)


@attendance_bp.route("/start-attendance")
def start_attendance():

    start_face_recognition()

    return "Attendance Session Closed"


@attendance_bp.route("/attendance")
def attendance():

    return "Attendance Page"