import cv2
import os


def capture_faces(student_id):

    save_path = f"datasets/student_{student_id}"

    os.makedirs(save_path, exist_ok=True)

    camera = cv2.VideoCapture(0)

    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    count = 0

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray,
            1.3,
            5
        )

        for (x, y, w, h) in faces:

            face = gray[y:y+h, x:x+w]

            count += 1

            cv2.imwrite(
                f"{save_path}/{count}.jpg",
                face
            )

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0,255,0),
                2
            )

            cv2.putText(
                frame,
                f"Captured: {count}/50",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

        cv2.imshow(
            "Face Registration",
            frame
        )

        if cv2.waitKey(1) == 13:
            break

        if count >= 50:
            break

    camera.release()

    cv2.destroyAllWindows()

    return count