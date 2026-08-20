from flask import Flask, render_template
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        hostname=socket.gethostname(),
        version=os.environ.get("APP_VERSION", "unknown"),
    )

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    # 0.0.0.0 = listen on all interfaces so it's reachable from outside
    app.run(host="0.0.0.0", port=5000)