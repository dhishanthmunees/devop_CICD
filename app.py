import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    version = os.getenv("APP_VERSION", "local")
    return f"<h1>My DevOps CI/CD Project</h1><p>Build number: {version}</p>"

@app.route("/health")
def health():
    return {"status": "ok"}
