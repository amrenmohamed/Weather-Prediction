from flask import Flask, request, jsonify
from flask_cors import CORS
from model import load_and_train

app = Flask(__name__)
CORS(app)
ID3 = load_and_train("data.csv")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json() or {}
    features = {
        "Outlook": data.get("Outlook"),
        "Temperature": data.get("Temperature"),
        "Humidity": data.get("Humidity"),
        "Wind": data.get("Wind")
    }
    # Validate inputs
    missing = [k for k, v in features.items() if v is None]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    pred, path = ID3.predict_with_path(features)
    return jsonify({"prediction": pred, "path": path})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)