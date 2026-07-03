import sqlite3
import json
from deepface import DeepFace

DB_NAME = "database/smartvision.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

cursor.execute("""
SELECT id, photo
FROM students
WHERE photo IS NOT NULL
""")

students = cursor.fetchall()

for student_id, photo in students:

    image_path = f"static/photos/{photo}"

    try:

        embedding = DeepFace.represent(
            img_path=image_path,
            model_name="Facenet512",
            enforce_detection=False
        )

        embedding_json = json.dumps(
            embedding[0]["embedding"]
        )

        cursor.execute("""
        UPDATE students
        SET embedding = ?
        WHERE id = ?
        """, (
            embedding_json,
            student_id
        ))

        print("Saved:", photo)

    except Exception as e:
        print(photo, e)

conn.commit()
conn.close()

print("Done")