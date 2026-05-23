# -*- coding: utf-8 -*-

from flask import Flask, jsonify, send_from_directory
import os

DIST_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../client/dist/index-BRhGBEfR.js"))

app = Flask(__name__)

@app.route("/api/hello")
def hello():
    return jsonify({"message": "Привет от Python backend в Docker!"})

@app.route("/", defaults={"path": ""})
def catch_all(path):
    requested = os.path.join(DIST_DIR, path)

    if path != "" and os.path.exists(requested):
        return send_from_directory(DIST_DIR, path)

    return send_from_directory(DIST_DIR, "index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
