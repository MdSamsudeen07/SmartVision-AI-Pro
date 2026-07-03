import cv2
import sqlite3
import json
import numpy as np
import os
import time

from deepface import DeepFace
from datetime import datetime

DB_NAME = "database/smartvision.db"
def mark_attendance(student_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    today = datetime.now().strftime("%Y-%m-%d")

    cursor.execute("""
    SELECT *
    FROM attendance
    WHERE student_id = ?
    AND date = ?
    """, (student_id, today))

    exists = cursor.fetchone()

    if not exists:

        cursor.execute("""
        INSERT INTO attendance(
            student_id,
            date,
            time,
            status
        )
        VALUES (?, ?, ?, ?)
        """, (
            student_id,
            today,
            datetime.now().strftime("%H:%M:%S"),
            "Present"
        ))

        conn.commit()

    conn.close()

def start_face_recognition():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    print("Frame Processing...")
    os.makedirs(
            "intruders",
            exist_ok=True
        )
    cursor.execute("""
                   SELECT id, name, embedding
                    FROM students
                    WHERE embedding IS NOT NULL""")
    students = cursor.fetchall()

    student_embeddings = []

    for student in students:

        embedding = np.array(
            json.loads(student[2])
        )

        embedding = (
            embedding /
            np.linalg.norm(embedding)
        )

        student_embeddings.append(
            (
                student[0],
                student[1],
                embedding
            )
        )
    conn.close()
    cap = cv2.VideoCapture(
            0,
            cv2.CAP_DSHOW
        )
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
 
    frame_count = 0
    marked_students = set()
    last_intruder_save = 0
    
    total_students = len(students)
    try:
        
        while True:

            frame_count += 1
            success, frame = cap.read()
            if not success:
                break
            
            if frame_count % 15 != 0:
                continue
            unknown_count = 0
            
            try:

                faces = DeepFace.extract_faces(
                    img_path=frame,
                    detector_backend="retinaface",
                    enforce_detection=False
                )

                if faces:
                    print("Faces Found:", len(faces))
                else:
                    print("No Faces Found")
                for face in faces:

                    x = face["facial_area"]["x"]
                    y = face["facial_area"]["y"]
                    w = face["facial_area"]["w"]
                    h = face["facial_area"]["h"]
                    
                    x = max(0, x)
                    y = max(0, y)
                    if w <= 0 or h <= 0:
                        continue

                    face_img = frame[y:y+h, x:x+w]

                    if face_img.size == 0:
                        continue
                    
                    embedding = DeepFace.represent(
                        img_path=face_img,
                        model_name="Facenet512",
                        detector_backend="skip",
                        enforce_detection=False
                    )
                    current_embedding = np.array(
                        embedding[0]["embedding"]
                    )
                    current_embedding = (
                        current_embedding /
                        np.linalg.norm(current_embedding)
                    )
                    
                    best_score = -1 
                    best_student = None

                    for student_id, student_name, stored_embedding in student_embeddings:

                        score = cosine_similarity(
                            stored_embedding,
                            current_embedding
                        )

                        if score > best_score:
                            best_score = score
                            best_student = (
                                student_id,
                                student_name
                            )

                    # THIS PART MUST BE INSIDE THE FACE LOOP

                    if best_student and best_score >= 0.85:
                        
                        student_id, student_name = best_student
                        
                        cv2.rectangle(
                            frame,
                            (x,y),
                            (x+w,y+h),
                            (0,255,0),
                            2
                        )

                        cv2.putText(
                            frame,student_name,
                            (x,y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0,255,0),
                            2
                        )
                        if student_id not in marked_students:
                            mark_attendance(student_id)
                            marked_students.add(student_id)    
                    else:

                        unknown_count += 1
                        if time.time() - last_intruder_save > 10:

                            path = f"intruders/intruder_{int(time.time())}.jpg"

                            cv2.imwrite(path, face_img)

                            conn = sqlite3.connect(DB_NAME)
                            cursor = conn.cursor()

                            cursor.execute(
                            """
                            INSERT INTO intruders(
                            image_path,
                            timestamp
                            )
                            VALUES (?,?)
                            """,
                            (
                                path,
                                datetime.now().strftime(
                                    "%Y-%m-%d %H:%M:%S"
                                )
                            )
                            )

                            conn.commit()
                            conn.close()

                            last_intruder_save = time.time()
                        
                        cv2.rectangle(
                            frame,
                            (x,y),
                            (x+w,y+h),
                            (0,0,255),
                            2
                        )

                        cv2.putText(
                            frame,
                            "UNKNOWN",
                            (x,y-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0,0,255),
                            2
                        )

            except Exception as e:
                print(
                    f"[ERROR] Face Recognition: {e}"
                )
            attendance_count = len(marked_students)
            cv2.rectangle(
                frame,
                (10,10),
                (320,180),
                (25,25,25),
                -1
            )

            cv2.putText(
                frame,
                "SMARTVISION AI",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,255),
                2
            )

            cv2.putText(
                frame,
                f"Attendance : {attendance_count}",
                (20,80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255,255,255),
                2
            )

            cv2.putText(
                frame,
                f"Registered : {total_students}",
                (20,115),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255,255,255),
                2
            )

            cv2.putText(
                frame,
                datetime.now().strftime("%I:%M:%S %p"),
                (20,150),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,255),
                2
            )
            if unknown_count > 0:

                cv2.putText(
                    frame,
                    "UNAUTHORIZED PERSON DETECTED",
                    (450,50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,0,255),
                    2
                )
            cv2.imshow("SmartVision Attendance", frame)

            if cv2.waitKey(1) == 27:
                break
    finally:
            cap.release()
            cv2.destroyAllWindows()
            
        
def cosine_similarity(a, b):
    return np.dot(a, b)