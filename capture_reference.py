import cv2

cap = cv2.VideoCapture(0)

while True:

    success, frame = cap.read()

    cv2.imshow("Capture", frame)

    key = cv2.waitKey(1)

    if key == ord("s"):
        cv2.imwrite("static/photos/mohamed.png", frame)
        break

cap.release()
cv2.destroyAllWindows()