from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# ML model load
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    weekly_self_study_hours = float(request.form["weekly_self_study_hours"])
    attendance_percentage = float(request.form["attendance_percentage"])
    class_participation = float(request.form["class_participation"])
    total_score = float(request.form["total_score"])

    data = np.array([[weekly_self_study_hours,
                      attendance_percentage,
                      class_participation,
                      total_score]])

    prediction = model.predict(data)

    result = "Low Performance" if prediction[0] == 1 else "Good Performance"

    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
