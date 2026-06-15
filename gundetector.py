import numpy as np
import cv2
import imutils
import datetime

# Load Haar Cascade
gun_cascade = cv2.CascadeClassifier('cascade.xml')
if gun_cascade.empty():
    raise IOError("Failed to load cascade.xml — check the path/file.")

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # CAP_DSHOW for Windows camera issues

firstFrame = None
detection_counter = 0
DETECTION_THRESHOLD = 5      # consecutive frames needed to confirm detection
WEIGHT_THRESHOLD = 2.0       # confidence threshold (tune based on testing)

while True:
    ret, frame = camera.read()
    if not ret or frame is None:
        break

    # Resize for faster processing
    frame = imutils.resize(frame, width=500)

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Initialize first frame
    if firstFrame is None:
        firstFrame = gray
        continue

    # Detect gun-like objects with confidence weights
    guns, rejectLevels, levelWeights = gun_cascade.detectMultiScale3(
        gray,
        scaleFactor=1.1,
        minNeighbors=15,
        minSize=(100, 100),
        outputRejectLevels=True
    )

    # Filter detections by confidence
    confirmed_guns = []
    for i, (x, y, w, h) in enumerate(guns):
        if levelWeights[i] > WEIGHT_THRESHOLD:
            confirmed_guns.append((x, y, w, h))

    # Draw rectangles around confirmed detections
    for (x, y, w, h) in confirmed_guns:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Temporal consistency check
    if len(confirmed_guns) > 0:
        detection_counter += 1
    else:
        detection_counter = 0

    gun_exist = detection_counter >= DETECTION_THRESHOLD

    # Add timestamp
    cv2.putText(frame, datetime.datetime.now().strftime("%A %d %B %Y %I:%M:%S %p"),
                (10, frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.35, (0, 0, 255), 1)

    if gun_exist:
        cv2.putText(frame, "GUN DETECTED", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        print("Guns detected -", datetime.datetime.now())

    # Show live feed
    cv2.imshow("Security Feed", frame)

    # Quit if 'q' is pressed
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

# Release camera and close windows
camera.release()
cv2.destroyAllWindows()