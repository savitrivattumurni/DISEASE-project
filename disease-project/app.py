from flask import Flask, render_template, request
from model import predict_disease

app = Flask(__name__)

def get_severity(values):
    score = sum(values)
    if score == 0:
        return "Healthy"
    elif score <= 2:
        return "Mild"
    elif score <= 4:
        return "Moderate"
    else:
        return "Severe"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    name = request.form.get("name")
    age = request.form.get("age")

    fever = int(request.form.get("fever"))
    cough = int(request.form.get("cough"))
    headache = int(request.form.get("headache"))
    fatigue = int(request.form.get("fatigue"))
    sore_throat = int(request.form.get("sore_throat"))
    body_pain = int(request.form.get("body_pain"))

    inputs = [fever, cough, headache, fatigue, sore_throat, body_pain]

    prediction = predict_disease(inputs)
    severity = get_severity(inputs)

    return render_template("index.html",
                           prediction=prediction,
                           severity=severity,
                           name=name,
                           age=age)

if __name__ == "__main__":
    app.run(debug=True)