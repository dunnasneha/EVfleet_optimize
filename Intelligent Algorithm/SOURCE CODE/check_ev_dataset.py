import os
import pandas as pd


# ==========================================================
# EV DATASET INSPECTION
# ==========================================================

DATASET_PATH = os.path.join(
    "dataset",
    "EV_Energy_Efficiency_Dataset.csv"
)


print()
print("=" * 60)
print("EV ENERGY EFFICIENCY DATASET")
print("=" * 60)
print()


# ==========================================================
# CHECK FILE
# ==========================================================

if not os.path.exists(DATASET_PATH):

    print("ERROR: Dataset file was not found.")
    print()
    print("Expected location:")
    print(DATASET_PATH)
    print()

    print("Please make sure the CSV is inside:")
    print("dataset/")
    print()

    raise SystemExit


# ==========================================================
# LOAD DATASET
# ==========================================================

try:

    df = pd.read_csv(
        DATASET_PATH
    )

except Exception as error:

    print("ERROR while reading the CSV:")
    print(error)

    raise SystemExit


# ==========================================================
# BASIC INFORMATION
# ==========================================================

print("File:")
print(DATASET_PATH)

print()

print("Number of rows:")
print(len(df))

print()

print("Number of columns:")
print(len(df.columns))

print()


# ==========================================================
# COLUMN NAMES
# ==========================================================

print("=" * 60)
print("DATASET COLUMNS")
print("=" * 60)

print()

for number, column in enumerate(
    df.columns,
    start=1
):

    print(
        f"{number}. {column}"
    )


# ==========================================================
# DATA TYPES
# ==========================================================

print()

print("=" * 60)
print("DATA TYPES")
print("=" * 60)

print()

print(
    df.dtypes.to_string()
)


# ==========================================================
# FIRST 5 RECORDS
# ==========================================================

print()

print("=" * 60)
print("FIRST 5 RECORDS")
print("=" * 60)

print()

print(
    df.head().to_string()
)


# ==========================================================
# MISSING VALUES
# ==========================================================

print()

print("=" * 60)
print("MISSING VALUES")
print("=" * 60)

print()

missing_values = df.isnull().sum()

print(
    missing_values.to_string()
)


# ==========================================================
# NUMERICAL SUMMARY
# ==========================================================

print()

print("=" * 60)
print("NUMERICAL SUMMARY")
print("=" * 60)

print()

print(
    df.describe().to_string()
)


# ==========================================================
# FINISHED
# ==========================================================

print()

print("=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)

print()