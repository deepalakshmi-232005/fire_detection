import cv2
import requests
import time

SERVER_URL = 'http://localhost:5000/detect'

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame")
        break

    _, img_encoded = cv2.imencode('.jpg', frame)
    try:
        response = requests.post(SERVER_URL, files={'image': img_encoded.tobytes()})
        result = response.json()
        print("🔥 Fire Detected!" if result.get("fire") else "✅ No Fire")
    except Exception as e:
        print("Error communicating with server:", e)

    time.sleep(2)  # Adjust frequency as neede