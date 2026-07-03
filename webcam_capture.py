from deepface import DeepFace
result = DeepFace.verify(
    img1_path="static/photos/mohamed.png",
    img2_path="webcam.jpg",
    model_name="Facenet512",
    detector_backend="retinaface",
    enforce_detection=False
)

print(result)