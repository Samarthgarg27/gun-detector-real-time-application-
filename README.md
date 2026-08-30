# VisionGuard – Real-Time Gun Detection System

**VisionGuard** is a real-time computer vision application designed to detect gun-like objects from live video streams. The system uses **Python, OpenCV, Haar Cascade Classifiers, and NumPy** to process video frames, identify potential weapons, and provide immediate visual feedback through bounding boxes and alerts.

## Features

* Real-Time Video Processing – Captures and processes frames from a live camera/video stream.
* Gun Detection – Uses a trained Haar Cascade classifier to identify potential gun-like objects.
* Bounding Box Detection – Highlights detected objects within the video frame.
* Alert Notification – Provides immediate feedback when a potential weapon is detected.
* Efficient Processing – Optimized frame processing for real-time surveillance applications.

## Technologies Used

* **Python** – Core programming language
* **OpenCV** – Video capture, image processing, object detection, and visualization
* **Haar Cascade** – Object detection classifier
* **NumPy** – Numerical and array-based image processing

## How It Works

```text
Camera / Video Stream
        ↓
   Capture Frame
        ↓
 Image Preprocessing
        ↓
 Convert to Grayscale
        ↓
 Haar Cascade Detection
        ↓
   Object Detected?
      ↙       ↘
    No         Yes
    ↓           ↓
Display      Bounding Box
Frame            ↓
              Alert
      ↘       ↙
       Next Frame
           ↓
         Repeat
```

## Project Workflow

1. The application initializes the camera or video source.
2. OpenCV captures video frames continuously.
3. Each frame is converted into grayscale for efficient processing.
4. The Haar Cascade classifier scans the frame for gun-like patterns.
5. When a potential gun is detected, its coordinates are obtained.
6. OpenCV draws a bounding box around the detected region.
7. An alert is triggered to provide immediate feedback.
8. The processed frame is displayed and the process continues for the next frame.

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/VisionGuard.git
cd VisionGuard
```

Install the required libraries:

```bash
pip install opencv-python numpy
```

## Run the Project

```bash
python main.py
```

Make sure the required Haar Cascade classifier file is present in the project directory before running the application.

## Use Cases

* Security surveillance
* CCTV monitoring
* Real-time threat detection
* Automated security assistance
* Computer vision learning and experimentation

## Future Improvements

* Replace Haar Cascade with a modern deep-learning detector such as YOLO.
* Improve detection accuracy using a larger and more diverse dataset.
* Add confidence scores.
* Implement object tracking across consecutive frames.
* Add detection logging and event history.
* Build a web-based monitoring dashboard.
* Support multiple camera feeds.

## Limitations

Haar Cascade detection can be affected by factors such as lighting, object orientation, background complexity, and the quality of the training data. Therefore, the system should be considered a computer vision prototype/assistance tool rather than a guaranteed security system.

## Author

**Samarth Garg**

B.Tech – Computer Science & Engineering (AI & ML)
