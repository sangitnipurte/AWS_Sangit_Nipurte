
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "AWS Flask Backend is Running Successfully!"

@app.route("/api")
def api():
    return jsonify({
        "status": "success",
        "message": "Flask Backend Deployed Successfully on AWS",
        "student": "Sangit Nipurte",
        "technology": "Python Flask"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
