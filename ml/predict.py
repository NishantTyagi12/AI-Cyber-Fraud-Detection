from flask import Flask, render_template, request
import joblib
import pandas as pd
import mysql.connector

# Flask app
app = Flask(__name__, template_folder="../templates")

# Load trained ML model
model = joblib.load("../model/fraud_model.pkl")


# MySQL connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Nishant@0511",
        database="cyber_fraud"
    )


# Get dashboard statistics
def get_statistics():

    db = get_db_connection()
    cursor = db.cursor()

    # Total transactions
    cursor.execute("""
                   SELECT COUNT(*)
                   FROM fraud_history
                   """)
    total_transactions = cursor.fetchone()[0]

    # Fraud count
    cursor.execute("""
                   SELECT COUNT(*)
                   FROM fraud_history
                   WHERE prediction = '🚨 Fraud Detected!'
                   """)
    fraud_count = cursor.fetchone()[0]

    # Safe count
    cursor.execute("""
                   SELECT COUNT(*)
                   FROM fraud_history
                   WHERE prediction = '✅ Transaction appears Safe.'
                   """)
    safe_count = cursor.fetchone()[0]

    # Calculate fraud rate
    if total_transactions > 0:
        fraud_rate = (fraud_count / total_transactions) * 100
    else:
        fraud_rate = 0

    cursor.close()
    db.close()

    return total_transactions, fraud_count, safe_count, fraud_rate


# Home page
@app.route("/")
def home():

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
                   SELECT *
                   FROM fraud_history
                   ORDER BY id DESC
                   """)

    history = cursor.fetchall()

    cursor.close()
    db.close()

    total, fraud, safe, fraud_rate = get_statistics()

    return render_template(
        "index.html",
        history=history,
        total_transactions=total,
        fraud_count=fraud,
        safe_count=safe,
        fraud_rate=fraud_rate
    )


# Prediction
@app.route("/predict", methods=["POST"])
def predict():

    amount = float(request.form["amount"])
    old_balance = float(request.form["old_balance"])
    new_balance = float(request.form["new_balance"])
    device_change = int(request.form["device_change"])
    location_change = int(request.form["location_change"])

    # Create input DataFrame
    data = pd.DataFrame([[
        amount,
        old_balance,
        new_balance,
        device_change,
        location_change
    ]], columns=[
        "amount",
        "old_balance",
        "new_balance",
        "device_change",
        "location_change"
    ])

    # ML prediction
    prediction = model.predict(data)[0]

    # Fraud probability
    probability = model.predict_proba(data)[0][1] * 100

    # Result
    if prediction == 1:
        result = "🚨 Fraud Detected!"
        status_class = "fraud"
    else:
        result = "✅ Transaction appears Safe."
        status_class = "safe"

    # Save prediction to MySQL
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("""
                   INSERT INTO fraud_history
                   (
                       amount,
                       old_balance,
                       new_balance,
                       device_change,
                       location_change,
                       prediction,
                       probability
                   )
                   VALUES (%s, %s, %s, %s, %s, %s, %s)
                   """, (
                       amount,
                       old_balance,
                       new_balance,
                       device_change,
                       location_change,
                       result,
                       probability
                   ))

    db.commit()

    cursor.close()
    db.close()

    # Get updated history
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
                   SELECT *
                   FROM fraud_history
                   ORDER BY id DESC
                   """)

    history = cursor.fetchall()

    cursor.close()
    db.close()

    # Get updated statistics
    total, fraud, safe, fraud_rate = get_statistics()

    return render_template(
        "index.html",
        result=result,
        probability=probability,
        status_class=status_class,
        history=history,
        total_transactions=total,
        fraud_count=fraud,
        safe_count=safe,
        fraud_rate=fraud_rate
    )


if __name__ == "__main__":
    app.run(debug=True)