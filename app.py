from flask import Flask, render_template, request, send_file
import joblib
import numpy as np
import sqlite3
import os
import pandas as pd
from pdf_report import create_pdf

app = Flask(__name__)

model = joblib.load("model.pkl")
accuracy = joblib.load("accuracy.pkl")

# Load dataset and get actual number of records
data = pd.read_csv("diabetes.csv")
dataset_records = len(data)


@app.route("/")
def home():
    return render_template(
    "index.html",
    model_accuracy=round(accuracy * 100, 2),
    dataset_records=dataset_records
)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        patient_name = request.form["PatientName"]
        gender = request.form["Gender"]

        pregnancies = float(request.form.get("Pregnancies", 0) or 0)
        glucose = float(request.form["Glucose"])
        bloodpressure = float(request.form["BloodPressure"])
        skinthickness = float(request.form["SkinThickness"])
        insulin = float(request.form["Insulin"])
        bmi = float(request.form["BMI"])
        dpf = float(request.form["DiabetesPedigreeFunction"])
        age = float(request.form["Age"])

        features = np.array([[pregnancies, glucose, bloodpressure,
                              skinthickness, insulin, bmi, dpf, age]])

        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        confidence = round(max(probability) * 100, 2)

        if prediction == 1:
            if confidence >= 90:
                result = "🔴 High Risk of Diabetes"
            elif confidence >= 75:
                result = "🟡 Moderate Risk of Diabetes"
            else:
                result = "🟠 Possible Risk of Diabetes"

            color = "#ff3b3b"
            advice = (
                "✔ Consult a healthcare professional.<br/>"
                "✔ Monitor blood sugar regularly.<br/>"
                "✔ Reduce sugar intake.<br/>"
                "✔ Exercise at least 30 minutes daily.<br/>"
                "✔ Maintain a healthy body weight.<br/>"
                "✔ Follow a balanced diet."
            )
            
        else:
            result = "🟢 Low Risk of Diabetes"
            color = "#00ff88"
            advice = (
                "✔ Continue a healthy lifestyle.<br/>"
                "✔ Exercise regularly.<br/>"
                "✔ Eat balanced meals.<br/>"
                "✔ Drink enough water.<br/>"
                "✔ Schedule regular health checkups."
            )

        connection = sqlite3.connect("patients.db")
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO patients
            (patient_name, gender, pregnancies, glucose, blood_pressure,
             skin_thickness, insulin, bmi, diabetes_pedigree, age,
             prediction, confidence)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            patient_name, gender, pregnancies, glucose, bloodpressure,
            skinthickness, insulin, bmi, dpf, age, result, confidence
        ))
        connection.commit()
        connection.close()

        filename = "Diabetes_Report.pdf"
        create_pdf(
            filename,
            patient_name,
            gender,
            pregnancies,
            glucose,
            bloodpressure,
            skinthickness,
            insulin,
            bmi,
            dpf,
            age,
            result,
            confidence,
            advice
        )

        return render_template(
            "index.html",
            patient_name=patient_name,
            gender=gender,
            prediction=result,
            confidence=confidence,
            advice=advice,
            color=color,
            model_accuracy=round(accuracy * 100, 2),
            dataset_records=dataset_records
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction="Error",
            confidence=0,
            advice=str(e),
            color="orange",
            model_accuracy=round(accuracy * 100, 2),
            dataset_records=dataset_records
        )


@app.route("/history")
def history():
    connection = sqlite3.connect("patients.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    records = cursor.fetchall()
    connection.close()
    return render_template("history.html", records=records)


@app.route("/download")
def download():
    pdf = "Diabetes_Report.pdf"
    if not os.path.exists(pdf):
        return "No PDF report found. Please make a prediction first.", 404
    return send_file(pdf, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
