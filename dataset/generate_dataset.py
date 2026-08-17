import os
import random
import pandas as pd

# =========================================================
# SETTINGS
# =========================================================

random.seed(42)

ROWS = 10000

# Project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Dataset folder
DATASET_DIR = os.path.join(
    BASE_DIR,
    "dataset"
)

# Output CSV
OUTPUT_FILE = os.path.join(
    DATASET_DIR,
    "fraud_data.csv"
)

os.makedirs(DATASET_DIR, exist_ok=True)


# =========================================================
# DATA GENERATION
# =========================================================

data = []

for _ in range(ROWS):

    # -----------------------------------------------------
    # Basic transaction information
    # -----------------------------------------------------

    amount = round(
        random.uniform(100, 100000),
        2
    )

    old_balance = round(
        random.uniform(500, 200000),
        2
    )

    new_balance = max(
        0,
        round(
            old_balance - amount,
            2
        )
    )

    # -----------------------------------------------------
    # Device change
    # -----------------------------------------------------

    device_change = random.choices(
        [0, 1],
        weights=[90, 10]
    )[0]

    # -----------------------------------------------------
    # Location change
    # -----------------------------------------------------

    location_change = random.choices(
        [0, 1],
        weights=[92, 8]
    )[0]

    # -----------------------------------------------------
    # Transaction hour
    # 0 - 23
    # -----------------------------------------------------

    transaction_hour = random.randint(
        0,
        23
    )

    # -----------------------------------------------------
    # Transaction frequency
    # Number of transactions recently
    # -----------------------------------------------------

    transaction_frequency = random.randint(
        1,
        30
    )

    # -----------------------------------------------------
    # Average transaction amount
    # -----------------------------------------------------

    avg_transaction_amount = round(
        random.uniform(500, 50000),
        2
    )

    # -----------------------------------------------------
    # Account age
    # -----------------------------------------------------

    account_age_days = random.randint(
        30,
        3000
    )

    # -----------------------------------------------------
    # Failed login / transaction attempts
    # -----------------------------------------------------

    failed_attempts = random.randint(
        0,
        5
    )

    # -----------------------------------------------------
    # Previous fraud history
    # -----------------------------------------------------

    previous_fraud_count = random.randint(
        0,
        3
    )

    # =====================================================
    # FRAUD PROBABILITY
    # =====================================================

    fraud_probability = 0.015

    # High transaction amount
    if amount > 50000:
        fraud_probability += 0.08

    if amount > 80000:
        fraud_probability += 0.10

    # New device
    if device_change == 1:
        fraud_probability += 0.18

    # New location
    if location_change == 1:
        fraud_probability += 0.18

    # Device + location change together
    if (
            device_change == 1
            and location_change == 1
    ):
        fraud_probability += 0.15

    # Unusual transaction time
    if (
            transaction_hour < 5
            or transaction_hour > 23
    ):
        fraud_probability += 0.12

    # Very high transaction frequency
    if transaction_frequency > 20:
        fraud_probability += 0.10

    # Transaction much higher than normal
    if (
            amount
            > avg_transaction_amount * 2
    ):
        fraud_probability += 0.12

    # New account
    if account_age_days < 90:
        fraud_probability += 0.08

    # Multiple failed attempts
    if failed_attempts >= 3:
        fraud_probability += 0.12

    # Previous fraud history
    if previous_fraud_count > 0:
        fraud_probability += 0.15

    # Large transaction compared with balance
    if amount > old_balance * 0.8:
        fraud_probability += 0.08

    # -----------------------------------------------------
    # Limit probability
    # -----------------------------------------------------

    fraud_probability = min(
        fraud_probability,
        0.95
    )

    # =====================================================
    # TARGET
    # =====================================================

    is_fraud = (
        1
        if random.random() < fraud_probability
        else 0
    )

    # =====================================================
    # SAVE ROW
    # =====================================================

    data.append({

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
            previous_fraud_count,

        "is_fraud":
            is_fraud
    })


# =========================================================
# CREATE DATAFRAME
# =========================================================

df = pd.DataFrame(
    data
)


# =========================================================
# SAVE CSV
# =========================================================

df.to_csv(
    OUTPUT_FILE,
    index=False
)


# =========================================================
# INFORMATION
# =========================================================

print()
print("=" * 70)
print("AI CYBER FRAUD DETECTION")
print("11-FEATURE DATASET GENERATED SUCCESSFULLY")
print("=" * 70)

print()

print(
    "Dataset location:"
)

print(
    OUTPUT_FILE
)

print()

print(
    "Total rows:",
    len(df)
)

print()

print(
    "Total columns:",
    len(df.columns)
)

print()

print(
    "Columns:"
)

for column in df.columns:

    print(
        "-",
        column
    )

print()

print(
    "Fraud distribution:"
)

print(
    df["is_fraud"].value_counts()
)

print()

fraud_percentage = (
        df["is_fraud"].mean()
        * 100
)

print(
    "Fraud percentage:",
    round(
        fraud_percentage,
        2
    ),
    "%"
)

print()

print(
    "Dataset preview:"
)

print(
    df.head()
)

print()

print("=" * 70)
print("DATASET GENERATION COMPLETED")
print("=" * 70)