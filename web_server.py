
from flask import Flask, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import time

app = Flask(__name__)

# Rate limiting configuration
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=[]
)

@app.route("/")
def home():
    return jsonify({
        "message": "HTTP Flood and Rate Limiting Research Server",
        "status": "Online"
    })

@app.route("/test")
@limiter.limit("5 per 10 seconds")
def test():
    time.sleep(0.05)

    return jsonify({
        "message": "Request received successfully",
        "status": "Success"
    })

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
