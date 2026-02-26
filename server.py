from flask import Flask, request, jsonify
import google.generativeai as genai
import base64
from PIL import Image
import io
import requests
from datetime import datetime

# 🔑 Replace with your actual Gemini API key
GEMINI_API_KEY = "AIzaSyDFtdZysD-rjFBBKALaEkKn6KTbDqy2NNM"

# 🔑 Replace with your actual Telegram bot token and chat ID
TELEGRAM_BOT_TOKEN = "7891928095:AAEkc5BZY1Lzb61mn4QDDnXmDwB0h60t5Pg"
TELEGRAM_CHAT_ID = "5504677547"

app = Flask(_name_)
genai.configure(api_key=GEMINI_API_KEY)

# ✅ Use the updated model name
model = genai.GenerativeModel("gemini-1.5-flash")

def detect_fire_with_gemini(image_data):
    img = Image.open(io.BytesIO(image_data))

    try:
        response = model.generate_content([
            "Is there any fire, flame, or visible burning in this image? Answer only 'yes' or 'no'.",
            img
        ])
        result = response.text.strip().lower()
        return "yes" in result
    except Exception as e:
        print("Gemini API error:", str(e))
        return False  # Treat as "no fire" on failure

def send_telegram_alert(image_data):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    message = f"🔥 Fire detected!\nTime: {timestamp}"
    send_message_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    send_photo_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto"

    # Send the text message first
    requests.post(send_message_url, data={'chat_id': TELEGRAM_CHAT_ID, 'text': message})

    # Send the image
    files = {'photo': ('fire.jpg', image_data)}
    requests.post(send_photo_url, data={'chat_id': TELEGRAM_CHAT_ID}, files=files)

@app.route('/detect', methods=['POST'])
def detect():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400

    image_data = request.files['image'].read()
    fire_detected = detect_fire_with_gemini(image_data)

    if fire_detected:
        send_telegram_alert(image_data)

    return jsonify({'fire': fire_detected})

if _name_ == '_main_':
    app.run(debug=True)