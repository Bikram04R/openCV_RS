import cv2

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    height, width = frame.shape[:2]

    half_frame = cv2.resize(
        frame,
        (width // 2, height // 2)
    )

    gray = cv2.cvtColor(
        half_frame,
        cv2.COLOR_BGR2GRAY
    )

    cv2.imshow("Half Resolution Grayscale", gray)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()