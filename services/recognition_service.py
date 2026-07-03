import cv2
import sqlite3
from datetime import datetime

from cloud.sync_service import sync_attendance_to_cloud

DB_NAME = "database/smartvision.db"
MODEL_PATH = "trained_model/trainer.yml"

# ==========================================================
# FACE DETECTOR
# ==========================================================

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# ==========================================================
# FACE RECOGNIZER
# ==========================================================

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(MODEL_PATH)

print("Face Recognition Model Loaded Successfully")


# ==========================================================
# GET STUDENT NAME
# ==========================================================

# ==========================================================
# GET STUDENT NAME
# ==========================================================

def get_student_name(student_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    print("\n" + "=" * 60)
    print("DATABASE LOOKUP")
    print("=" * 60)

    print("Predicted Student ID:", student_id)

    # Show all students
    cursor.execute("""
        SELECT id, name, roll_no
        FROM students
    """)

    students = cursor.fetchall()

    print("\nALL STUDENTS IN DATABASE:")

    if len(students) == 0:
        print("No students found.")

    for student in students:
        print(student)

    # Search matching ID
    cursor.execute("""
        SELECT id, name
        FROM students
        WHERE id = ?
    """, (student_id,))

    row = cursor.fetchone()

    print("\nQUERY RESULT:", row)

    conn.close()

    if row:

        print("MATCH FOUND:", row[1])

        return row[1]

    print("NO MATCH FOUND")

    return "Unknown"


# ==========================================================
# MARK ATTENDANCE
# ==========================================================

def mark_attendance(student_id):

    print("\n" + "=" * 60)
    print("ATTENDANCE MODULE")
    print("=" * 60)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    print("Student ID :", student_id)
    print("Date       :", today)

    # Check existing attendance
    cursor.execute("""
        SELECT *
        FROM attendance
        WHERE student_id = ?
        AND date = ?
    """, (student_id, today))

    existing = cursor.fetchone()

    print("Attendance Exists:", existing)

    if existing:

        print("Attendance Already Marked")

        conn.close()

        return

    current_time = datetime.now().strftime("%H:%M:%S")

    # Save attendance locally
    cursor.execute("""
        INSERT INTO attendance (
            student_id,
            date,
            time,
            status
        )
        VALUES (?, ?, ?, ?)
    """, (
        student_id,
        today,
        current_time,
        "Present"
    ))

    conn.commit()
    conn.close()

    print("\nSQLite Attendance Saved Successfully")

    # ==================================================
    # MONGODB SYNC
    # ==================================================

    try:

        print("\n" + "=" * 60)
        print("STARTING MONGODB SYNC")
        print("=" * 60)

        sync_attendance_to_cloud(
            student_id=student_id,
            date=today,
            time=current_time,
            status="Present"
        )

        print("MongoDB Sync Successful")

    except Exception as e:

        print("MongoDB Sync Failed")
        print("Error:", str(e))

    print("=" * 60)
# ==========================================================
# VIDEO STREAM
# ==========================================================

def generate_recognition_frames():

    print("\n" + "=" * 60)
    print("RECOGNITION MODULE STARTED")
    print("=" * 60)

    camera = cv2.VideoCapture(0)

    while True:

        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(50, 50)
        )

        for (x, y, w, h) in faces:

            face_roi = gray[y:y+h, x:x+w]

            try:

                student_id, confidence = recognizer.predict(
                    face_roi
                )

                confidence_score = int(
                    100 * (1 - confidence / 300)
                )

                print("\n" + "=" * 60)
                print("PREDICTION RESULT")
                print("=" * 60)

                print("Predicted Student ID :", student_id)
                print("Raw Confidence       :", confidence)
                print("Confidence Score     :", confidence_score)

                name = get_student_name(student_id)

                print("Student Name         :", name)

                if confidence_score > 50 and name != "Unknown":

                    mark_attendance(student_id)

                    color = (0, 255, 0)

                    text = f"{name} ({confidence_score}%)"

                    print("STATUS : RECOGNIZED")

                else:

                    color = (0, 0, 255)

                    text = "Unknown"

                    print("STATUS : UNKNOWN")

                print("=" * 60)

            except Exception as e:

                print("Recognition Error:")
                print(str(e))

                color = (0, 0, 255)
                text = "Unknown"

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                color,
                2
            )

            cv2.putText(
                frame,
                text,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

        ret, buffer = cv2.imencode(
            ".jpg",
            frame
        )

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n' +
            frame +
            b'\r\n'
        )

    camera.release()