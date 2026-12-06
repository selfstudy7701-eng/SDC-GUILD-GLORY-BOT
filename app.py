from flask import Flask, render_template, jsonify
from datetime import datetime, timezone

app = Flask(__name__, static_folder="static", template_folder="templates")

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/status")
def status():
    return jsonify({
        "service": "SDC GUILD GLORY BOT",
        "status": "dashboard_ready",
        "mode": "safe_dashboard",
        "time": datetime.now(timezone.utc).isoformat()
    })

@app.get("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(__import__("os").environ.get("PORT", 5000)))
