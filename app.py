from flask import Flask, request
import os, requests

app = Flask(__name__)

BOT_TOKEN = os.environ["8377505583:AAFxdtUOT62_IPSSftQfd1TDkDY09KIrM2E"]
CHAT_ID = os.environ["-1003524387494"]

@app.get("/")
def home():
    return "alive", 200

@app.post("/webhook")
def webhook():
    data = request.get_json(silent=True) or {}
    text = data.get("message") or data.get("text") or str(data)

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": text, "disable_web_page_preview": True}
    r = requests.post(url, json=payload, timeout=10)
    return ("OK", 200) if r.ok else (r.text, 400)
