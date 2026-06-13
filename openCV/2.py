import cv2
import time

# Start webcam
cap = cv2.VideoCapture(0)

# Set HD resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

prev_time = 0
image_count = 1

while True:

    success, frame = cap.read()

    if not success:
        break

    # Calculate FPS
    current_time = time.time()
    fps = 1 / (current_time - prev_time)
    prev_time = current_time

    # Display FPS
    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Instructions
    cv2.putText(
        frame,
        "Press S to Save | Q to Quit",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.imshow("Webcam FPS Capture", frame)

    key = cv2.waitKey(1) & 0xFF

    # Save image
    if key == ord('s'):
        filename = f"image_{image_count}.png"
        cv2.imwrite(filename, frame)
        print(f"Saved: {filename}")
        image_count += 1

    # Quit
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()