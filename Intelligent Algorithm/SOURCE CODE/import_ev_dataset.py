import os
import sys

import pandas as pd

import django


# ==========================================================
# DJANGO SETUP
# ==========================================================

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings"
)

django.setup()


from admin_panel.models import Vehicle


# ==========================================================
# DATASET PATH
# ==========================================================

DATASET_PATH = os.path.join(
    "dataset",
    "EV_Energy_Efficiency_Dataset.csv"
)


# ==========================================================
# HEADER
# ==========================================================

print()
print("=" * 60)
print("INTELLIGENT EV FLEET - DATASET IMPORT")
print("=" * 60)
print()


# ==========================================================
# CHECK DATASET
# ==========================================================

if not os.path.exists(DATASET_PATH):

    print("ERROR: Dataset file not found.")

    print()

    print(
        "Expected location:"
    )

    print(
        DATASET_PATH
    )

    print()

    sys.exit()


# ==========================================================
# LOAD DATASET
# ==========================================================

print("Loading dataset...")

try:

    df = pd.read_csv(
        DATASET_PATH
    )

except Exception as error:

    print()
    print("ERROR while reading dataset:")
    print(error)

    sys.exit()


print(
    f"Dataset loaded successfully: {len(df)} records"
)

print()


# ==========================================================
# REQUIRED COLUMNS
# ==========================================================

required_columns = [

    "Model year",

    "Make",

    "Model",

    "Vehicle class",

    "Motor (kW)",

    "Recharge time (h)",

    "Energy Efficiency (km/kWh)",

]


# ==========================================================
# CHECK COLUMNS
# ==========================================================

missing_columns = [

    column

    for column in required_columns

    if column not in df.columns

]


if missing_columns:

    print(
        "ERROR: Required columns are missing."
    )

    print()

    for column in missing_columns:

        print(
            f"- {column}"
        )

    print()

    sys.exit()


# ==========================================================
# REMOVE INVALID ROWS
# ==========================================================

df = df.dropna(
    subset=required_columns
).reset_index(
    drop=True
)


print(
    f"Valid dataset records: {len(df)}"
)

print()


# ==========================================================
# EXISTING VEHICLES
# ==========================================================

existing_vehicles = list(
    Vehicle.objects.all().order_by(
        "id"
    )
)


print("=" * 60)
print("IMPORT INFORMATION")
print("=" * 60)

print()

print(
    f"Existing vehicles in database: "
    f"{len(existing_vehicles)}"
)

print(
    f"Dataset records: "
    f"{len(df)}"
)

print()


# ==========================================================
# IMPORT COUNTERS
# ==========================================================

updated_count = 0

created_count = 0

skipped_count = 0


# ==========================================================
# IMPORT DATA
# ==========================================================

for index, row in df.iterrows():

    try:

        model_year = int(
            row["Model year"]
        )

        make = str(
            row["Make"]
        ).strip()

        model_name = str(
            row["Model"]
        ).strip()

        vehicle_class = str(
            row["Vehicle class"]
        ).strip()

        motor_kw = float(
            row["Motor (kW)"]
        )

        recharge_time = float(
            row["Recharge time (h)"]
        )

        efficiency = float(
            row[
                "Energy Efficiency (km/kWh)"
            ]
        )


    except (
        TypeError,
        ValueError
    ):

        skipped_count += 1

        continue


    # ------------------------------------------------------
    # EXISTING VEHICLE
    # ------------------------------------------------------

    if index < len(existing_vehicles):

        vehicle = existing_vehicles[index]

        vehicle.model_year = model_year

        vehicle.make = make

        vehicle.model_name = model_name

        vehicle.vehicle_class = vehicle_class

        vehicle.motor_kw = motor_kw

        vehicle.recharge_time = recharge_time


        # Keep vehicle name useful in the dashboard.

        vehicle.vehicle_name = model_name


        # Store vehicle class as the vehicle type.

        vehicle.vehicle_type = vehicle_class


        # --------------------------------------------------
        # Preserve existing operational information.
        #
        # These fields are not available in the Kaggle
        # energy-efficiency dataset.
        # --------------------------------------------------

        if not vehicle.battery_capacity:

            vehicle.battery_capacity = 60


        if not vehicle.current_battery:

            vehicle.current_battery = 100


        if not vehicle.range_per_charge:

            vehicle.range_per_charge = (
                efficiency * 60
            )


        if not vehicle.load_capacity:

            vehicle.load_capacity = 100


        vehicle.save()

        updated_count += 1


    # ------------------------------------------------------
    # NEW VEHICLE
    # ------------------------------------------------------

    else:

        vehicle_number = (
            f"KGL-EV-{index + 1:04d}"
        )


        # Make sure the generated number is unique.

        while Vehicle.objects.filter(
            vehicle_number=vehicle_number
        ).exists():

            index += 1

            vehicle_number = (
                f"KGL-EV-{index + 1:04d}"
            )


        vehicle = Vehicle.objects.create(

            vehicle_number=vehicle_number,

            vehicle_name=model_name,

            vehicle_type=vehicle_class,

            model_year=model_year,

            make=make,

            model_name=model_name,

            vehicle_class=vehicle_class,

            motor_kw=motor_kw,

            recharge_time=recharge_time,

            # ------------------------------------------------
            # Operational defaults.
            # The Kaggle dataset does not contain these fields.
            # ------------------------------------------------

            battery_capacity=60,

            current_battery=100,

            range_per_charge=(
                efficiency * 60
            ),

            load_capacity=100,

            status="AVAILABLE",

        )


        created_count += 1


# ==========================================================
# IMPORT SUMMARY
# ==========================================================

print()
print("=" * 60)
print("IMPORT COMPLETED")
print("=" * 60)

print()

print(
    f"Vehicles updated : {updated_count}"
)

print(
    f"Vehicles created : {created_count}"
)

print(
    f"Rows skipped     : {skipped_count}"
)

print()

print(
    f"Total vehicles in database: "
    f"{Vehicle.objects.count()}"
)

print()


# ==========================================================
# SAMPLE RECORDS
# ==========================================================

print("=" * 60)
print("SAMPLE IMPORTED VEHICLES")
print("=" * 60)

print()


sample_vehicles = Vehicle.objects.all().order_by(
    "id"
)[:5]


for vehicle in sample_vehicles:

    print(
        f"Vehicle Number : {vehicle.vehicle_number}"
    )

    print(
        f"Make           : {vehicle.make}"
    )

    print(
        f"Model          : {vehicle.model_name}"
    )

    print(
        f"Model Year     : {vehicle.model_year}"
    )

    print(
        f"Vehicle Class  : {vehicle.vehicle_class}"
    )

    print(
        f"Motor          : {vehicle.motor_kw} kW"
    )

    print(
        f"Recharge Time  : {vehicle.recharge_time} h"
    )

    print()


# ==========================================================
# FINISHED
# ==========================================================

print("=" * 60)

print(
    "The Kaggle vehicle information is now "
    "connected to the Django Vehicle database."
)

print("=" * 60)

print()