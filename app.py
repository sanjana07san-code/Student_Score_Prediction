from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
model = joblib.load("model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        study_hours = float(request.form["study_hours"])
        attendance = float(request.form["attendance"])
        previous_score = float(request.form["previous_score"])
        assignments = float(request.form["assignments"])
        sleep_hours = float(request.form["sleep_hours"])

        features = np.array([[
            study_hours,
            attendance,
            previous_score,
            assignments,
            sleep_hours
        ]])

        prediction = model.predict(features)[0]

        prediction = round(prediction, 2)

        return render_template(
            "result.html",
            prediction=prediction
        )

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    app.run(debug=True)