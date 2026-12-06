from flask import Flask, send_from_directory, jsonify, abort
from datetime import datetime, timezone
import os

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/static/<path:filename>")
def assets(filename):
    if filename not in ["style.css", "app.js"]:
        abort(404)
    return send_from_directory(".", filename)

@app.route("/api/status")
def status():
    return jsonify({
        "service": "SDC GUILD GLORY BOT",
        "status": "dashboard_ready",
        "time": datetime.now(timezone.utc).isoformat()
    })

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0",
            port=int(os.environ.get("PORT", 5000)))
    
