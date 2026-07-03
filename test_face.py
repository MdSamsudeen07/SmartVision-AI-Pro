# test_face.py

from deepface import DeepFace

result = DeepFace.verify(
    img1_path="path_to_mohamed.jpg",
    img2_path="path_to_mohamed.jpg",
    enforce_detection=False
)

print(result["verified"])