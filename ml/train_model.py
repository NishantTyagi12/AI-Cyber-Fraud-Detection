import os
import pickle
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "model"
)

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "fraud_model.pkl"
)

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)


# ============================================================
# 11 FEATURES
# ============================================================

FEATURES = [

    "amount",

    "old_balance",

    "new_balance",

    "device_change",

    "location_change",

    "transaction_hour",

    "transaction_frequency",

    "avg_transaction_amount",

    "account_age_days",

    "failed_attempts",

    "previous_fraud_count"
]


# ============================================================
# CREATE DEMO TRAINING DATA
# ============================================================

np.random.seed(42)

NUMBER_OF_ROWS = 5000


data = {

    "amount":
        np.random.uniform(
            100,
            50000,
            NUMBER_OF_ROWS
        ),

    "old_balance":
        np.random.uniform(
            1000,
            100000,
            NUMBER_OF_ROWS
        ),

    "new_balance":
        np.random.uniform(
            0,
            100000,
            NUMBER_OF_ROWS
        ),

    "device_change":
        np.random.randint(
            0,
            2,
            NUMBER_OF_ROWS
        ),

    "location_change":
        np.random.randint(
            0,
            2,
            NUMBER_OF_ROWS
        ),

    "transaction_hour":
        np.random.randint(
            0,
            24,
            NUMBER_OF_ROWS
        ),

    "transaction_frequency":
        np.random.randint(
            1,
            30,
            NUMBER_OF_ROWS
        ),

    "avg_transaction_amount":
        np.random.uniform(
            100,
            30000,
            NUMBER_OF_ROWS
        ),

    "account_age_days":
        np.random.randint(
            10,
            3000,
            NUMBER_OF_ROWS
        ),

    "failed_attempts":
        np.random.randint(
            0,
            6,
            NUMBER_OF_ROWS
        ),

    "previous_fraud_count":
        np.random.randint(
            0,
            4,
            NUMBER_OF_ROWS
        )
}


df = pd.DataFrame(data)


# ============================================================
# CREATE FRAUD LABEL
# ============================================================

risk_score = (

        (df["amount"] > 30000) * 2

        + (df["device_change"] == 1) * 2

        + (df["location_change"] == 1) * 2

        + (
                (df["transaction_hour"] < 5)
                |
                (df["transaction_hour"] > 23)
        ) * 1

        + (df["transaction_frequency"] > 20) * 1

        + (
                df["avg_transaction_amount"] > 20000
        ) * 1

        + (df["failed_attempts"] >= 3) * 2

        + (df["previous_fraud_count"] >= 1) * 3
)


# Fraud = 1
# Legitimate = 0

df["fraud"] = (
        risk_score >= 4
).astype(int)


# ============================================================
# FEATURES AND TARGET
# ============================================================

X = df[FEATURES]

y = df["fraud"]


print("=" * 60)

print(
    "11-FEATURE AI FRAUD MODEL TRAINING"
)

print("=" * 60)

print(
    "Features:"
)

for feature in FEATURES:
    print(
        " -",
        feature
    )

print()

print(
    "Dataset size:",
    len(df)
)

print(
    "Fraud transactions:",
    int(y.sum())
)

print(
    "Legitimate transactions:",
    int((y == 0).sum())
)


# ============================================================
# TRAIN TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y
)


# ============================================================
# RANDOM FOREST MODEL
# ============================================================

model = RandomForestClassifier(

    n_estimators=200,

    max_depth=12,

    random_state=42,

    class_weight="balanced"
)


print()

print(
    "Training model..."
)


model.fit(
    X_train,
    y_train
)


# ============================================================
# TEST MODEL
# ============================================================

y_pred = model.predict(
    X_test
)


accuracy = accuracy_score(
    y_test,
    y_pred
)


print()

print(
    "Model Accuracy:",
    round(
        accuracy * 100,
        2
    ),
    "%"
)


print()

print(
    "Classification Report:"
)

print(
    classification_report(
        y_test,
        y_pred
    )
)


# ============================================================
# SAVE MODEL
# ============================================================

with open(
        MODEL_PATH,
        "wb"
) as file:

    pickle.dump(
        model,
        file
    )


print()

print("=" * 60)

print(
    "MODEL SAVED SUCCESSFULLY!"
)

print(
    "Model path:"
)

print(
    MODEL_PATH
)

print("=" * 60)