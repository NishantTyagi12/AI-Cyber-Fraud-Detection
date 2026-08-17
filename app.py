from flask import Flask, render_template, request, redirect, url_for, session
import os
import pickle
import numpy as np

app = Flask(__name__)

# ============================================================
# SECRET KEY
# ============================================================

app.secret_key = "ai-cyber-fraud-secret-key"


# ============================================================
# BASE DIRECTORY
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ============================================================
# MODEL PATH
# ============================================================

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "fraud_model.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

model = None

try:

    if os.path.exists(MODEL_PATH):

        with open(MODEL_PATH, "rb") as file:
            model = pickle.load(file)

        print("=" * 60)
        print("AI CYBER FRAUD DETECTION SYSTEM")
        print("=" * 60)
        print("Model loaded successfully!")
        print("Model path:", MODEL_PATH)

        if hasattr(model, "feature_names_in_"):

            print(
                "Model features:",
                list(model.feature_names_in_)
            )

    else:

        print("=" * 60)
        print("MODEL FILE NOT FOUND")
        print("=" * 60)
        print("Expected path:")
        print(MODEL_PATH)

except Exception as e:

    print("=" * 60)
    print("MODEL LOAD ERROR")
    print("=" * 60)
    print(e)

    model = None


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return redirect(
        url_for("login")
    )


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form.get(
            "username",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        ).strip()

        if username and password:

            session["username"] = username

            if "transaction_history" not in session:

                session["transaction_history"] = []

            return redirect(
                url_for("dashboard")
            )

        error = "Please enter username and password."

    return render_template(
        "login.html",
        error=error
    )


# ============================================================
# DASHBOARD
# ============================================================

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


# ============================================================
# ABOUT PAGE
# ============================================================

@app.route("/about")
def about():

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    return render_template(
        "about.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(
        url_for("login")
    )


# ============================================================
# TRANSACTION HISTORY
# ============================================================

@app.route("/transaction-history")
def transaction_history():

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    history = session.get(
        "transaction_history",
        []
    )

    return render_template(
        "transaction_history.html",
        history=history
    )


# ============================================================
# CLEAR TRANSACTION HISTORY
# ============================================================

@app.route(
    "/clear-history",
    methods=["POST"]
)
def clear_history():

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    session["transaction_history"] = []

    session.modified = True

    return redirect(
        url_for("transaction_history")
    )


# ============================================================
# FRAUD DETECTION
# ============================================================

@app.route(
    "/fraud-detection",
    methods=["GET", "POST"]
)
def fraud_detection():

    if "username" not in session:

        return redirect(
            url_for("login")
        )

    result = None
    error = None
    risk_score = 0

    # ========================================================
    # DEFAULT FORM DATA
    # ========================================================

    form_data = {

        "transaction_type": "TRANSFER",

        "amount": "",

        "old_balance": "",

        "new_balance": "",

        "device_change": "0",

        "location_change": "0",

        "transaction_hour": "",

        "transaction_frequency": "",

        "avg_transaction_amount": "",

        "account_age_days": "",

        "failed_attempts": "",

        "previous_fraud_count": ""
    }


    # ========================================================
    # POST
    # ========================================================

    if request.method == "POST":

        try:

            # ==================================================
            # FORM VALUES
            # ==================================================

            transaction_type = request.form.get(
                "transaction_type",
                "TRANSFER"
            ).strip()

            amount = request.form.get(
                "amount",
                ""
            ).strip()

            old_balance = request.form.get(
                "old_balance",
                ""
            ).strip()

            new_balance = request.form.get(
                "new_balance",
                ""
            ).strip()

            device_change = request.form.get(
                "device_change",
                "0"
            ).strip()

            location_change = request.form.get(
                "location_change",
                "0"
            ).strip()

            transaction_hour = request.form.get(
                "transaction_hour",
                ""
            ).strip()

            transaction_frequency = request.form.get(
                "transaction_frequency",
                ""
            ).strip()

            avg_transaction_amount = request.form.get(
                "avg_transaction_amount",
                ""
            ).strip()

            account_age_days = request.form.get(
                "account_age_days",
                ""
            ).strip()

            failed_attempts = request.form.get(
                "failed_attempts",
                ""
            ).strip()

            previous_fraud_count = request.form.get(
                "previous_fraud_count",
                ""
            ).strip()


            # ==================================================
            # SAVE FORM VALUES
            # ==================================================

            form_data = {

                "transaction_type":
                    transaction_type,

                "amount":
                    amount,

                "old_balance":
                    old_balance,

                "new_balance":
                    new_balance,

                "device_change":
                    device_change,

                "location_change":
                    location_change,

                "transaction_hour":
                    transaction_hour,

                "transaction_frequency":
                    transaction_frequency,

                "avg_transaction_amount":
                    avg_transaction_amount,

                "account_age_days":
                    account_age_days,

                "failed_attempts":
                    failed_attempts,

                "previous_fraud_count":
                    previous_fraud_count
            }


            # ==================================================
            # CHECK ALL 11 FEATURES
            # ==================================================

            required_values = [

                amount,
                old_balance,
                new_balance,
                device_change,
                location_change,
                transaction_hour,
                transaction_frequency,
                avg_transaction_amount,
                account_age_days,
                failed_attempts,
                previous_fraud_count
            ]

            if any(
                    value == ""
                    for value in required_values
            ):

                error = (
                    "Please enter all 11 features."
                )

                return render_template(
                    "fraud_detection.html",
                    result=result,
                    error=error,
                    risk_score=risk_score,
                    form_data=form_data
                )


            # ==================================================
            # CONVERT NUMBERS
            # ==================================================

            amount = float(amount)

            old_balance = float(
                old_balance
            )

            new_balance = float(
                new_balance
            )

            device_change = float(
                device_change
            )

            location_change = float(
                location_change
            )

            transaction_hour = float(
                transaction_hour
            )

            transaction_frequency = float(
                transaction_frequency
            )

            avg_transaction_amount = float(
                avg_transaction_amount
            )

            account_age_days = float(
                account_age_days
            )

            failed_attempts = float(
                failed_attempts
            )

            previous_fraud_count = float(
                previous_fraud_count
            )


            # ==================================================
            # VALIDATION
            # ==================================================

            if amount < 0:
                raise ValueError(
                    "Transaction amount cannot be negative."
                )

            if old_balance < 0:
                raise ValueError(
                    "Old balance cannot be negative."
                )

            if new_balance < 0:
                raise ValueError(
                    "New balance cannot be negative."
                )

            if device_change not in [0, 1]:
                raise ValueError(
                    "Device Change must be 0 or 1."
                )

            if location_change not in [0, 1]:
                raise ValueError(
                    "Location Change must be 0 or 1."
                )

            if not 0 <= transaction_hour <= 23:
                raise ValueError(
                    "Transaction hour must be between 0 and 23."
                )

            if transaction_frequency < 0:
                raise ValueError(
                    "Transaction frequency cannot be negative."
                )

            if avg_transaction_amount < 0:
                raise ValueError(
                    "Average transaction amount cannot be negative."
                )

            if account_age_days < 0:
                raise ValueError(
                    "Account age cannot be negative."
                )

            if failed_attempts < 0:
                raise ValueError(
                    "Failed attempts cannot be negative."
                )

            if previous_fraud_count < 0:
                raise ValueError(
                    "Previous fraud count cannot be negative."
                )


            # ==================================================
            # CHECK MODEL
            # ==================================================

            if model is None:

                raise ValueError(
                    "ML model is not loaded. "
                    "Please fix model/fraud_model.pkl first."
                )


            # ==================================================
            # 11 FEATURES
            # ==================================================

            feature_values = {

                "amount":
                    amount,

                "old_balance":
                    old_balance,

                "new_balance":
                    new_balance,

                "device_change":
                    device_change,

                "location_change":
                    location_change,

                "transaction_hour":
                    transaction_hour,

                "transaction_frequency":
                    transaction_frequency,

                "avg_transaction_amount":
                    avg_transaction_amount,

                "account_age_days":
                    account_age_days,

                "failed_attempts":
                    failed_attempts,

                "previous_fraud_count":
                    previous_fraud_count
            }


            # ==================================================
            # MODEL INPUT
            # ==================================================

            if hasattr(
                    model,
                    "feature_names_in_"
            ):

                model_features = list(
                    model.feature_names_in_
                )

                print(
                    "Model expects:",
                    model_features
                )


                missing_features = [

                    feature

                    for feature in model_features

                    if feature not in feature_values
                ]


                if missing_features:

                    raise ValueError(

                        "Model requires these features: "
                        + ", ".join(
                            missing_features
                        )
                    )


                X = np.array([

                    [
                        feature_values[feature]

                        for feature in model_features
                    ]

                ])

            else:

                X = np.array([

                    [

                        amount,

                        old_balance,

                        new_balance,

                        device_change,

                        location_change,

                        transaction_hour,

                        transaction_frequency,

                        avg_transaction_amount,

                        account_age_days,

                        failed_attempts,

                        previous_fraud_count

                    ]

                ])


            # ==================================================
            # PREDICTION
            # ==================================================

            prediction = model.predict(X)[0]


            # ==================================================
            # RISK SCORE
            # ==================================================

            if hasattr(
                    model,
                    "predict_proba"
            ):

                probabilities = model.predict_proba(X)[0]

                if len(probabilities) >= 2:

                    risk_score = round(
                        float(
                            probabilities[1]
                        ) * 100,
                        2
                    )

                else:

                    risk_score = (
                        100
                        if prediction == 1
                        else 0
                    )

            else:

                risk_score = (
                    100
                    if prediction == 1
                    else 0
                )


            # ==================================================
            # RESULT
            # ==================================================

            if str(prediction).lower() in [

                "1",
                "true",
                "fraud",
                "yes"

            ]:

                result = (
                    "Transaction is Fraudulent"
                )

            else:

                result = (
                    "Transaction is Legitimate"
                )


            # ==================================================
            # SAVE HISTORY
            # ==================================================

            history = session.get(
                "transaction_history",
                []
            )

            history.append({

                "transaction_type":
                    transaction_type,

                "amount":
                    amount,

                "old_balance":
                    old_balance,

                "new_balance":
                    new_balance,

                "device_change":
                    int(device_change),

                "location_change":
                    int(location_change),

                "transaction_hour":
                    int(transaction_hour),

                "transaction_frequency":
                    int(transaction_frequency),

                "avg_transaction_amount":
                    avg_transaction_amount,

                "account_age_days":
                    int(account_age_days),

                "failed_attempts":
                    int(failed_attempts),

                "previous_fraud_count":
                    int(previous_fraud_count),

                "result":
                    result,

                "risk_score":
                    risk_score
            })

            session["transaction_history"] = history

            session.modified = True


            # ==================================================
            # CONSOLE
            # ==================================================

            print("=" * 60)

            print(
                "TRANSACTION TYPE:",
                transaction_type
            )

            print(
                "PREDICTION:",
                prediction
            )

            print(
                "RESULT:",
                result
            )

            print(
                "RISK SCORE:",
                risk_score
            )

            print("=" * 60)


        except ValueError as e:

            error = str(e)


        except Exception as e:

            error = (
                    "Prediction Error: "
                    + str(e)
            )

            print(
                "PREDICTION ERROR:",
                e
            )


    # ========================================================
    # RENDER
    # ========================================================

    return render_template(

        "fraud_detection.html",

        result=result,

        error=error,

        risk_score=risk_score,

        form_data=form_data
    )


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    print("=" * 60)
    print("FLASK SERVER STARTING")
    print("=" * 60)

    app.run(

        debug=True,

        host="127.0.0.1",

        port=5000
    )