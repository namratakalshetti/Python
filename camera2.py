import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Press 's' to save photo, 'q' to quit.")

img_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow("Camera", frame)

    key = cv2.waitKey(1) & 0xFF

    # Press 's' to save photo
    if key == ord('s'):
        img_name = f"photo_{img_count}.jpg"
        cv2.imwrite(img_name, frame)
        print(f"Photo saved: {img_name}")
        img_count += 1

    # Press 'q' to quit
    elif key == ord('q'):c
        print("Closing camera...")
        break

cap.release()
cv2.destroyAllWindows()