import os
import socket
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template

app = Flask(__name__)

APP_NAME = "Flask Docker Demo Service"
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

SAMPLE_TASKS = [
    {"id": 1, "title": "Initialize Python Flask application", "status": "completed"},
    {"id": 2, "title": "Configure Git & push to GitHub", "status": "in_progress"},
    {"id": 3, "title": "Containerize with Docker", "status": "pending"},
]


@app.route("/")
def home():
    """Render the application dashboard page."""
    return render_template(
        "index.html",
        app_name=APP_NAME,
        app_version=APP_VERSION,
        hostname=socket.gethostname(),
        timestamp=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        tasks=SAMPLE_TASKS,
    )


@app.route("/health")
def health():
    """Return service health status."""
    return jsonify(
        {
            "status": "healthy",
            "service": APP_NAME,
            "version": APP_VERSION,
            "hostname": socket.gethostname(),
        }
    ), 200


@app.route("/api/tasks")
def get_tasks():
    """Return sample tasks as JSON."""
    return jsonify({"count": len(SAMPLE_TASKS), "tasks": SAMPLE_TASKS}), 200


@app.route("/api/info")
def get_info():
    """Return application metadata."""
    return jsonify(
        {
            "app": APP_NAME,
            "version": APP_VERSION,
            "author": "suryakant Singh",
            "endpoints": ["/", "/health", "/api/tasks", "/api/info"],
        }
    ), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
