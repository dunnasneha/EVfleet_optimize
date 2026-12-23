import os

import joblib
import pandas as pd


# ==========================================================
# PATHS
# ==========================================================

DATASET_PATH = os.path.join(
    "dataset",
    "EV_Energy_Efficiency_Dataset.csv"
)

MODEL_PATH = os.path.join(
    "dataset",
    "ev_energy_efficiency_model.pkl"
)


# ==========================================================
# HEADER
# ==========================================================

print()
print("=" * 60)
print("EV ENERGY EFFICIENCY - ML MODEL TEST")
print("=" * 60)
print()


# ==========================================================
# CHECK FILES
# ==========================================================

if not os.path.exists(DATASET_PATH):

    print("ERROR: Dataset not found.")

    print(
        f"Expected: {DATASET_PATH}"
    )

    raise SystemExit


if not os.path.exists(MODEL_PATH):

    print("ERROR: Trained ML model not found.")

    print(
        f"Expected: {MODEL_PATH}"
    )

    raise SystemExit


# ==========================================================
# LOAD DATASET
# ==========================================================

print("Loading dataset...")

df = pd.read_csv(
    DATASET_PATH
)

print(
    f"Dataset records: {len(df)}"
)

print()


# ==========================================================
# LOAD MODEL
# ==========================================================

print("Loading trained ML model...")

model = joblib.load(
    MODEL_PATH
)

print("ML model loaded successfully.")

print()


# ==========================================================
# SELECT TEST RECORD
# ==========================================================

test_record = df.iloc[0]


print("=" * 60)
print("TEST VEHICLE")
print("=" * 60)

print()

print(
    f"Model Year       : {test_record['Model year']}"
)

print(
    f"Make             : {test_record['Make']}"
)

print(
    f"Model            : {test_record['Model']}"
)

print(
    f"Vehicle Class    : {test_record['Vehicle class']}"
)

print(
    f"Motor            : {test_record['Motor (kW)']} kW"
)

print(
    f"Recharge Time    : {test_record['Recharge time (h)']} h"
)

print(
    f"Actual Efficiency: "
    f"{test_record['Energy Efficiency (km/kWh)']:.4f} km/kWh"
)

print()


# ==========================================================
# PREPARE INPUT
# ==========================================================

input_data = pd.DataFrame({

    "Model year": [
        test_record["Model year"]
    ],

    "Make": [
        test_record["Make"]
    ],

    "Model": [
        test_record["Model"]
    ],

    "Vehicle class": [
        test_record["Vehicle class"]
    ],

    "Motor (kW)": [
        test_record["Motor (kW)"]
    ],

    "Recharge time (h)": [
        test_record["Recharge time (h)"]
    ],

})


# ==========================================================
# ML PREDICTION
# ==========================================================

prediction = model.predict(
    input_data
)


predicted_efficiency = float(
    prediction[0]
)


# ==========================================================
# DISPLAY PREDICTION
# ==========================================================

print("=" * 60)
print("ML PREDICTION")
print("=" * 60)

print()

print(
    f"Actual Energy Efficiency    : "
    f"{test_record['Energy Efficiency (km/kWh)']:.4f} km/kWh"
)

print(
    f"Predicted Energy Efficiency : "
    f"{predicted_efficiency:.4f} km/kWh"
)

print()


# ==========================================================
# PREDICTION ERROR
# ==========================================================

actual_efficiency = float(
    test_record[
        "Energy Efficiency (km/kWh)"
    ]
)


absolute_error = abs(
    actual_efficiency
    -
    predicted_efficiency
)


print(
    f"Absolute Prediction Error   : "
    f"{absolute_error:.4f} km/kWh"
)

print()


# ==========================================================
# RESULT
# ==========================================================

print("=" * 60)

if absolute_error <= 0.50:

    print(
        "RESULT: ML MODEL TEST PASSED"
    )

else:

    print(
        "RESULT: ML MODEL NEEDS REVIEW"
    )

print("=" * 60)

print()