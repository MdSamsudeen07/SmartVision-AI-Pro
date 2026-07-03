from deepface import DeepFace

result = DeepFace.verify(
    img1_path=r"C:\Users\Lenovo\Desktop\Smart Vision\static\photos\mohamed.png",
    img2_path=r"C:\Users\Lenovo\Desktop\Smart Vision\static\photos\mohamed.png"
)

print(result)