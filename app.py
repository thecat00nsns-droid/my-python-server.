
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "My test server is online!"

@app.route("/test", methods=["POST"])
def test():
    data = request.get_json(silent=True) or {}
    return jsonify({
        "status": "success",
        "received": data
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
