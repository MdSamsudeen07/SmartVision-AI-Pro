import os
import cv2
import numpy as np
from PIL import Image


def train_model():

    print("\n" + "=" * 60)
    print("STARTING TRAINING")
    print("=" * 60)

    # -------------------------------
    # PATH CHECK
    # -------------------------------

    dataset_path = os.path.abspath("dataset")

    print("CURRENT WORKING DIRECTORY:")
    print(os.getcwd())

    print("\nDATASET PATH:")
    print(dataset_path)

    print("\nDATASET EXISTS:")
    print(os.path.exists(dataset_path))

    if not os.path.exists(dataset_path):
        raise Exception("Dataset folder not found")

    print("\nDATASET CONTENTS:")
    print(os.listdir(dataset_path))

    # -------------------------------
    # RECOGNIZER
    # -------------------------------

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    labels = []

    # -------------------------------
    # LOAD IMAGES
    # -------------------------------

    for student_name in os.listdir(dataset_path):

        student_folder = os.path.join(
            dataset_path,
            student_name
        )

        if not os.path.isdir(student_folder):
            continue

        print("\n" + "=" * 60)
        print("STUDENT FOLDER:")
        print(student_folder)

        try:

            student_id = int(
                student_name.split("_")[1]
            )

            print("DATABASE ID:", student_id)

        except:

            print(
                f"Skipping Invalid Folder: {student_name}"
            )

            continue

        for image_name in os.listdir(student_folder):

            image_path = os.path.join(
                student_folder,
                image_name
            )

            try:

                image = Image.open(
                    image_path
                ).convert("L")

                image_np = np.array(
                    image,
                    dtype=np.uint8
                )

                faces.append(image_np)

                labels.append(student_id)

                print(
                    f"Loaded: {image_path}"
                )

            except Exception as e:

                print(
                    f"FAILED: {image_path}"
                )

                print(e)

    # -------------------------------
    # SUMMARY
    # -------------------------------

    print("\n" + "=" * 60)
    print("TRAINING SUMMARY")
    print("=" * 60)

    print("Faces Loaded :", len(faces))
    print("Labels Loaded:", len(labels))

    print("Unique Labels:", set(labels))

    if len(faces) == 0:

        raise Exception(
            "No face images found"
        )

    # -------------------------------
    # TRAIN
    # -------------------------------

    print("\nTraining Model...")

    recognizer.train(
        faces,
        np.array(labels)
    )

    # -------------------------------
    # SAVE MODEL
    # -------------------------------

    os.makedirs(
        "trained_model",
        exist_ok=True
    )

    model_path = os.path.abspath(
        "trained_model/trainer.yml"
    )

    print("\nMODEL SAVE PATH:")
    print(model_path)

    recognizer.save(model_path)

    print("\nMODEL EXISTS:")
    print(
        os.path.exists(model_path)
    )

    if os.path.exists(model_path):

        print("\nTRAINING SUCCESSFUL")

    else:

        raise Exception(
            "trainer.yml not created"
        )

    print("=" * 60)