import cv2

# Load the Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Start the webcam (0 = default camera)
cap = cv2.VideoCapture(0)

print("🎥 Starting camera... Press 'q' to quit.")

while True:
    # Read a frame from the webcam
    ret, frame = cap.read()
    
    if not ret:
        print("❌ Failed to grab frame")
        break

    # Convert the frame to grayscale (face detection works better on grayscale)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces (returns list of rectangles)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    # Draw rectangles around the faces
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Show the video with rectangles
    cv2.imshow("🧠 Face Detector", frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("👋 Exiting...")
        break

# Release the webcam and close windows
cap.release()
cv2.destroyAllWindows()
