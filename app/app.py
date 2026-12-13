from flask import Flask, jsonify, render_template
import os

app = Flask(__name__)

APP_NAME = "DevOps Deployment Platform"


@app.route("/")
def index():
    return render_template(
        "index.html",
        app_name=APP_NAME
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": APP_NAME,
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development"),
        "status": "running"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=False)

