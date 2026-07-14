from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "DevSecOps Pipeline is live!"

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
