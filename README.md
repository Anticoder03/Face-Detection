
# 👁️ Face Detection using OpenCV (Haar Cascade)

This is a simple real-time face detection project built using **Python + OpenCV**.
It uses **Haar Cascade Classifier** to detect faces from your webcam and draws green rectangles around them — old-school, reliable, and fast.

---

## 🚀 Features

* 📸 Real-time face detection using your webcam
* 🧠 Uses Haar Cascade — lightweight and fast
* 🟩 Draws bounding boxes around detected faces
* 💨 Extremely lightweight, works on low-end systems
* 🔧 Just run the script — no setup headaches

---

## 🛠️ Requirements

Make sure you have the required dependencies:

```bash
pip install opencv-python
```

Python automatically includes the Haar cascade file via:

```
cv2.data.haarcascades
```

No need to download anything manually.

---

## ▶️ Run the Program

```bash
python face_detector.py
```

Press **q** to quit anytime.

---

## 📌 How It Works

1. Loads the Haar Cascade model for face detection.
2. Captures frames from your webcam.
3. Converts frames to grayscale (because Haar works better on grayscale images).
4. Detects faces using `detectMultiScale()`.
5. Draws rectangles around the detected faces.

Super simple, super reliable.

---

## 📁 File Content Overview

### `face_detector.py`

* Load Haar model
* Start webcam
* Detect faces
* Draw boxes
* Show live feed
* Quit with 'q'

---

## 📸 Screenshot (Optional)

Add this after you test:

```
![Face Detector Screenshot](screenshot.png)
```

---

## 💡 Future Enhancements

If you wanna take this forward:

* Face recognition (OpenCV + LBPH / FaceNet)
* Smile detection
* Eye detection
* Blur faces for privacy
* Save detected faces automatically


