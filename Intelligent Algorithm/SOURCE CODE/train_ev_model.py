import os
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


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
print("INTELLIGENT EV FLEET - ML MODEL TRAINING")
print("=" * 60)
print()


# ==========================================================
# CHECK DATASET
# ==========================================================

if not os.path.exists(DATASET_PATH):

    print("ERROR: Dataset not found.")
    print()
    print("Expected:")
    print(DATASET_PATH)
    print()

    raise SystemExit


# ==========================================================
# LOAD DATASET
# ==========================================================

print("Loading dataset...")

df = pd.read_csv(
    DATASET_PATH
)

print(
    f"Dataset loaded successfully: {len(df)} records"
)

print()


# ==========================================================
# FEATURES
# ==========================================================

features = [

    "Model year",

    "Make",

    "Model",

    "Vehicle class",

    "Motor (kW)",

    "Recharge time (h)",

]


target = "Energy Efficiency (km/kWh)"


# ==========================================================
# CHECK REQUIRED COLUMNS
# ==========================================================

required_columns = features + [target]

missing_columns = [

    column

    for column in required_columns

    if column not in df.columns

]


if missing_columns:

    print("ERROR: Required columns are missing:")

    for column in missing_columns:

        print(
            f"- {column}"
        )

    print()

    raise SystemExit


# ==========================================================
# REMOVE EMPTY VALUES
# ==========================================================

df = df.dropna(
    subset=required_columns
)


print(
    f"Records available for training: {len(df)}"
)

print()


# ==========================================================
# INPUT AND TARGET
# ==========================================================

X = df[features]

y = df[target]


# ==========================================================
# CATEGORICAL FEATURES
# ==========================================================

categorical_features = [

    "Make",

    "Model",

    "Vehicle class",

]


# ==========================================================
# NUMERICAL FEATURES
# ==========================================================

numerical_features = [

    "Model year",

    "Motor (kW)",

    "Recharge time (h)",

]


# ==========================================================
# PREPROCESSING
# ==========================================================

preprocessor = ColumnTransformer(

    transformers=[

        (

            "categorical",

            OneHotEncoder(
                handle_unknown="ignore"
            ),

            categorical_features

        ),

        (

            "numerical",

            "passthrough",

            numerical_features

        ),

    ]

)


# ==========================================================
# MACHINE LEARNING MODEL
# ==========================================================

model = RandomForestRegressor(

    n_estimators=200,

    random_state=42,

    max_depth=None,

    min_samples_split=2,

    min_samples_leaf=1,

    n_jobs=-1,

)


# ==========================================================
# COMPLETE ML PIPELINE
# ==========================================================

pipeline = Pipeline(

    steps=[

        (

            "preprocessing",

            preprocessor

        ),

        (

            "model",

            model

        ),

    ]

)


# ==========================================================
# TRAIN / TEST SPLIT
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42

)


print("=" * 60)
print("TRAINING INFORMATION")
print("=" * 60)

print()

print(
    f"Training records : {len(X_train)}"
)

print(
    f"Testing records  : {len(X_test)}"
)

print()

print("Training Random Forest model...")
print()


# ==========================================================
# TRAIN MODEL
# ==========================================================

pipeline.fit(

    X_train,

    y_train

)


print("Model training completed.")
print()


# ==========================================================
# PREDICTION
# ==========================================================

predictions = pipeline.predict(
    X_test
)


# ==========================================================
# MODEL EVALUATION
# ==========================================================

mae = mean_absolute_error(

    y_test,

    predictions

)


r2 = r2_score(

    y_test,

    predictions

)


# ==========================================================
# DISPLAY RESULTS
# ==========================================================

print("=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print()

print(
    f"Mean Absolute Error : {mae:.4f}"
)

print(
    f"R² Score            : {r2:.4f}"
)

print()


# ==========================================================
# SAVE MODEL
# ==========================================================

joblib.dump(

    pipeline,

    MODEL_PATH

)


print("=" * 60)
print("MODEL SAVED")
print("=" * 60)

print()

print(
    "Model file:"
)

print(
    MODEL_PATH
)

print()

print(
    "The trained ML model is ready to use."
)

print()

print("=" * 60)
print("TRAINING COMPLETED SUCCESSFULLY")
print("=" * 60)

print()