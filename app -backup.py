from flask import Flask, render_template, request, redirect, url_for, session
import joblib
import pandas as pd
import os

# =========================================================
# FLASK APP
# =========================================================

app = Flask(__name__)
app.secret_key = "ai-cyber-fraud-secret-key"


# =========================================================
# MODEL PATH
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "fraud_model.pkl"
)


# =========================================================
# LOAD MODEL
# =========================================================

model = None

try:

    model = joblib.load(MODEL_PATH)

    print("\n========================================")
    print("AI CYBER FRAUD DETECTION SYSTEM")
    print("========================================")
    print("Model loaded successfully!")
    print("Model path:", MODEL_PATH)

    if hasattr(model, "feature_names_in_"):

        print("\nMODEL EXPECTED FEATURES:")

        print(
            list(model.feature_names_in_)
        )

except Exception as e:

    print("\n========================================")
    print("MODEL LOADING ERROR")
    print("========================================")

    print(
        type(e).__name__,
        "-",
        str(e)
    )


# =========================================================
# HOME
# =========================================================

@app.route("/")
def home():

    return redirect(
        url_for("login")
    )


# =========================================================
# LOGIN
# =========================================================

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():

    if request.method == "POST":

        username = request.form.get(
            "username",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        ).strip()

        # LOGIN DETAILS

        if (
                username == "admin"
                and password == "1234"
        ):

            session["username"] = username

            return redirect(
                url_for("dashboard")
            )

        return render_template(
            "login.html",
            error="Invalid Username or Password!"
        )

    return render_template(
        "login.html"
    )


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


# =========================================================
# FRAUD DETECTION
# =========================================================

@app.route(
    "/fraud-detection",
    methods=["GET", "POST"]
)
def fraud_detection():

    # -----------------------------------------------------
    # LOGIN CHECK
    # -----------------------------------------------------

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    # -----------------------------------------------------
    # DEFAULT VALUES
    # -----------------------------------------------------

    result = None
    result_type = None

    risk_score = None

    transaction_summary = None

    # -----------------------------------------------------
    # GET REQUEST
    # -----------------------------------------------------

    if request.method == "GET":

        return render_template(
            "fraud_detection.html",
            result=result,
            result_type=result_type,
            risk_score=risk_score,
            transaction_summary=transaction_summary
        )

    # -----------------------------------------------------
    # POST REQUEST
    # -----------------------------------------------------

    try:

        print("\n========================================")
        print("FRAUD DETECTION REQUEST")
        print("========================================")

        # =================================================
        # GET FORM DATA
        # =================================================

        transaction_type = request.form.get(
            "transaction_type",
            ""
        ).strip().upper()

        amount_text = request.form.get(
            "amount",
            ""
        ).strip()

        old_balance_text = request.form.get(
            "old_balance",
            ""
        ).strip()

        new_balance_text = request.form.get(
            "new_balance",
            ""
        ).strip()

        device_change_text = request.form.get(
            "device_change",
            ""
        ).strip()

        location_change_text = request.form.get(
            "location_change",
            ""
        ).strip()

        # =================================================
        # PRINT INPUT
        # =================================================

        print(
            "Transaction Type:",
            transaction_type
        )

        print(
            "Amount:",
            amount_text
        )

        print(
            "Old Balance:",
            old_balance_text
        )

        print(
            "New Balance:",
            new_balance_text
        )

        print(
            "Device Change:",
            device_change_text
        )

        print(
            "Location Change:",
            location_change_text
        )

        # =================================================
        # REQUIRED FIELD CHECK
        # =================================================

        if not transaction_type:

            return render_template(
                "fraud_detection.html",
                result="Please select transaction type.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if not amount_text:

            return render_template(
                "fraud_detection.html",
                result="Please enter transaction amount.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if not old_balance_text:

            return render_template(
                "fraud_detection.html",
                result="Please enter old balance.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if not new_balance_text:

            return render_template(
                "fraud_detection.html",
                result="Please enter new balance.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if device_change_text == "":

            return render_template(
                "fraud_detection.html",
                result="Please select device change.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if location_change_text == "":

            return render_template(
                "fraud_detection.html",
                result="Please select location change.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        # =================================================
        # CLEAN NUMBERS
        # =================================================

        amount_text = (
            amount_text
            .replace(",", "")
            .replace("₹", "")
            .strip()
        )

        old_balance_text = (
            old_balance_text
            .replace(",", "")
            .replace("₹", "")
            .strip()
        )

        new_balance_text = (
            new_balance_text
            .replace(",", "")
            .replace("₹", "")
            .strip()
        )

        # =================================================
        # CONVERT
        # =================================================

        amount = float(
            amount_text
        )

        old_balance = float(
            old_balance_text
        )

        new_balance = float(
            new_balance_text
        )

        device_change = int(
            device_change_text
        )

        location_change = int(
            location_change_text
        )

        # =================================================
        # VALIDATE NUMBERS
        # =================================================

        if amount < 0:

            return render_template(
                "fraud_detection.html",
                result="Transaction amount cannot be negative.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if old_balance < 0:

            return render_template(
                "fraud_detection.html",
                result="Old balance cannot be negative.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if new_balance < 0:

            return render_template(
                "fraud_detection.html",
                result="New balance cannot be negative.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if device_change not in [0, 1]:

            return render_template(
                "fraud_detection.html",
                result="Invalid device change.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        if location_change not in [0, 1]:

            return render_template(
                "fraud_detection.html",
                result="Invalid location change.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        # =================================================
        # CHECK MODEL
        # =================================================

        if model is None:

            return render_template(
                "fraud_detection.html",
                result="ML model is not loaded.",
                result_type="error",
                risk_score=None,
                transaction_summary=None
            )

        # =================================================
        # CREATE MODEL INPUT
        # =================================================

        input_data = pd.DataFrame([

            {
                "amount": amount,

                "old_balance": old_balance,

                "new_balance": new_balance,

                "device_change": device_change,

                "location_change": location_change
            }

        ])

        print("\n========================================")
        print("MODEL INPUT")
        print("========================================")

        print(input_data)

        # =================================================
        # MODEL FEATURE CHECK
        # =================================================

        if hasattr(
                model,
                "feature_names_in_"
        ):

            model_features = list(
                model.feature_names_in_
            )

            print(
                "\nMODEL FEATURES:",
                model_features
            )

            # ---------------------------------------------
            # MISSING FEATURES
            # ---------------------------------------------

            missing_features = [

                feature

                for feature in model_features

                if feature
                   not in input_data.columns

            ]

            if missing_features:

                print(
                    "MISSING:",
                    missing_features
                )

                return render_template(
                    "fraud_detection.html",
                    result=(
                            "Model requires additional features: "
                            +
                            ", ".join(
                                missing_features
                            )
                    ),
                    result_type="error",
                    risk_score=None,
                    transaction_summary=None
                )

            # ---------------------------------------------
            # EXACT ORDER
            # ---------------------------------------------

            input_data = input_data[
                model_features
            ]

        # =================================================
        # PREDICTION
        # =================================================

        prediction = model.predict(
            input_data
        )[0]

        print(
            "\nMODEL PREDICTION:",
            prediction
        )

        # =================================================
        # RISK SCORE
        # =================================================

        risk_score = None

        if hasattr(
                model,
                "predict_proba"
        ):

            try:

                probabilities = (
                    model
                    .predict_proba(
                        input_data
                    )[0]
                )

                classes = list(
                    model.classes_
                )

                print(
                    "MODEL CLASSES:",
                    classes
                )

                print(
                    "PROBABILITIES:",
                    probabilities
                )

                if 1 in classes:

                    fraud_index = (
                        classes.index(1)
                    )

                    risk_score = round(
                        float(
                            probabilities[
                                fraud_index
                            ]
                        ) * 100,
                        2
                    )

            except Exception as e:

                print(
                    "Risk score error:",
                    e
                )

        # =================================================
        # FALLBACK RISK SCORE
        # =================================================

        if risk_score is None:

            if int(prediction) == 1:

                risk_score = 100.0

            else:

                risk_score = 0.0

        # =================================================
        # RESULT
        # =================================================

        if int(prediction) == 1:

            result = (
                "🚨 Fraudulent Transaction Detected!"
            )

            result_type = "fraud"

        else:

            result = (
                "✅ Transaction is Legitimate."
            )

            result_type = "safe"

        # =================================================
        # RISK LEVEL
        # =================================================

        if risk_score < 30:

            risk_level = "Low Risk"

        elif risk_score < 70:

            risk_level = "Medium Risk"

        else:

            risk_level = "High Risk"

        # =================================================
        # TRANSACTION SUMMARY
        # =================================================

        transaction_summary = {

            "transaction_type":
                transaction_type,

            "amount":
                amount,

            "old_balance":
                old_balance,

            "new_balance":
                new_balance,

            "device_change":
                "Yes"
                if device_change == 1
                else "No",

            "location_change":
                "Yes"
                if location_change == 1
                else "No",

            "risk_level":
                risk_level
        }

        # =================================================
        # DEBUG OUTPUT
        # =================================================

        print("\n========================================")
        print("FINAL RESULT")
        print("========================================")

        print(
            "Result:",
            result
        )

        print(
            "Risk Score:",
            risk_score
        )

        print(
            "Risk Level:",
            risk_level
        )

        print(
            "Summary:",
            transaction_summary
        )

        # =================================================
        # RETURN RESULT
        # =================================================

        return render_template(

            "fraud_detection.html",

            result=result,

            result_type=result_type,

            risk_score=risk_score,

            risk_level=risk_level,

            transaction_summary=transaction_summary
        )

    # =====================================================
    # VALUE ERROR
    # =====================================================

    except ValueError as e:

        print(
            "\nVALUE ERROR:",
            str(e)
        )

        return render_template(

            "fraud_detection.html",

            result=(
                "Invalid numerical value. "
                "Please enter valid numbers."
            ),

            result_type="error",

            risk_score=None,

            transaction_summary=None
        )

    # =====================================================
    # GENERAL ERROR
    # =====================================================

    except Exception as e:

        print("\n========================================")
        print("PREDICTION ERROR")
        print("========================================")

        print(
            type(e).__name__
        )

        print(
            str(e)
        )

        return render_template(

            "fraud_detection.html",

            result=(
                    "Prediction Error: "
                    +
                    type(e).__name__
                    +
                    " - "
                    +
                    str(e)
            ),

            result_type="error",

            risk_score=None,

            transaction_summary=None
        )


# =========================================================
# LOGOUT
# =========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("login")
    )


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    print("\n========================================")
    print("AI CYBER FRAUD DETECTION")
    print("========================================")

    print(
        "Open: http://127.0.0.1:5000"
    )

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )