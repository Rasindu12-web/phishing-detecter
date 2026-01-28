from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Model load කිරීම
model = pickle.load(open("model/phishing_model.pkl", "rb"))
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    if request.method == "POST":
        text = request.form["email_text"]
        vec = vectorizer.transform([text])
        prediction = model.predict(vec)[0]
    return render_template("index.html", prediction=prediction)

# Optional: API version
@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json()
    text = data["email_text"]
    vec = vectorizer.transform([text])
    prediction = model.predict(vec)[0]
    return {"prediction": prediction}

if __name__ == "__main__":
    app.run(debug=True)
