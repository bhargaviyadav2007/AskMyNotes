from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "message": "AskMyNotes Classifier API is running",
        "model_loaded": True
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)