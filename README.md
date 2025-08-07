# 🚗 Car Detection using OpenCV

This project implements **real-time car detection** using OpenCV and Haar Cascade Classifiers. It captures video from a webcam, detects cars in each frame, and gives a traffic alert based on the number of cars detected.

---

## 📸 Project Overview

The system performs the following steps:

1. Loads a Haar cascade classifier (`cars.xml`) for vehicle detection.
2. Captures live video from the webcam.
3. Converts each frame to grayscale for faster processing.
4. Detects cars in the frame.
5. Draws bounding boxes around detected cars.
6. Displays the number of cars detected.
7. Provides a **traffic warning** if the number of cars exceeds a threshold.

---

## 🧰 Technologies Used

- **Python 3.6+**
- **OpenCV**
- **Imutils**
- **Haar Cascade XML file** for vehicle detection (`cars.xml`)

---

## 🛠️ Setup Instructions

### 🔹 1. Clone the Repository

```bash
git clone https://github.com/your-username/car-detection.git
cd car-detection
