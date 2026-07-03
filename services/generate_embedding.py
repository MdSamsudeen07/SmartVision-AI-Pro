# services/generate_embedding.py

from deepface import DeepFace
import json


def generate_embedding(image_path):

    embedding = DeepFace.represent(
        img_path=image_path,
        model_name="Facenet512",
        enforce_detection=False
    )

    return json.dumps(
        embedding[0]["embedding"]
    )