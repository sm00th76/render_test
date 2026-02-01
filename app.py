from flask import Flask, request, jsonify
from mailer import send_email

app = Flask(__name__)

@app.get("/")
def home():
    return {"ok": True, "message": "Service alive"}

@app.get("/ping")
def ping():
    ip = request.headers.get("X-Forwarded-For", request.remote_addr)
    ua = request.headers.get("User-Agent", "unknown")

    send_email(
        subject="Render Ping Triggered",
        body=f"Good afternoon 😄\n\nPing received.\nIP: {ip}\nUA: {ua}"
    )
    return jsonify({"ok": True, "message": "Email sent from /ping"})
