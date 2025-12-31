from flask import Flask, request
import os
import requests

app = Flask(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]  # like -1003524387494

@app.get("/")
def home():
    return "alive", 200

@app.post("/webhook")
def tv_webhook():
    text = ""

    # 1) Try JSON (some alerts send JSON)
    data = request.get_json(silent=True)
    if isinstance(data, dict):
        text = (
            data.get("message")
            or data.get("alert_message")
            or data.get("text")
            or ""
        )

    # 2) Try form-data (some services send this way)
    if not text:
        text = request.form.get("message", "") or request.form.get("text", "")

    # 3) Fallback: raw body (TradingView often sends plain text here)
    if not text:
        raw = request.get_data(as_text=True)  # decodes bytes safely
        text = raw.strip()

    # 4) Last resort: never send empty
    if not text:
        text = "⚠️ Received webhook, but message was empty."

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "disable_web_page_preview": True,
    }

    r = requests.post(url, json=payload, timeout=10)
    return ("OK", 200) if r.ok else (r.text, 400)
