from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load your trained model (adjust filename if needed)
model = joblib.load("model.pkl")

@app.route("/")
def home():
    return "Flask ML API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    print("Incoming data:", data)   # Debugging line
    features = data["features"]
    prediction = model.predict([features])
    return jsonify({"prediction": prediction.tolist()})


if __name__ == "__main__":
    app.run(debug=True)
