from flask import Flask, render_template, Response
import cv2
import pandas as pd
from datetime import datetime

app = Flask(__name__)

camera = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

attendance_data = []

def generate_frames():

    while True:
        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        for (x, y, w, h) in faces:

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            name = "AUTHORIZED USER"

            cv2.putText(
                frame,
                name,
                (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            time_now = datetime.now().strftime("%H:%M:%S")

            attendance_data.append([name, time_now])

        ret, buffer = cv2.imencode('.jpg', frame)

        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/attendance')
def attendance():

    df = pd.DataFrame(
        attendance_data,
        columns=["Name", "Time"]
    )

    df.to_csv("attendance.csv", index=False)

    records = df.values.tolist()

    return render_template(
        'attendance.html',
        records=records
    )

if __name__ == "__main__":
    app.run(debug=True)