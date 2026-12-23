import os
import math

import joblib
import pandas as pd

from django.conf import settings

from .models import Vehicle


# ==========================================================
# ML MODEL PATH
# ==========================================================

MODEL_PATH = os.path.join(
    settings.BASE_DIR,
    "dataset",
    "ev_energy_efficiency_model.pkl"
)


# ==========================================================
# COMMON HYDERABAD LOCATION COORDINATES
# ==========================================================
#
# These coordinates are used only for project-level
# simulated route distance estimation.
#
# This system does NOT use Google Maps API.
#
# ==========================================================

LOCATION_COORDINATES = {

    "begumpet": (
        17.4435,
        78.4676
    ),

    "secunderabad": (
        17.4399,
        78.4983
    ),

    "hitech city": (
        17.4483,
        78.3915
    ),

    "hitex city": (
        17.4736,
        78.3731
    ),

    "kukatpally": (
        17.4849,
        78.4138
    ),

    "manikonda": (
        17.4056,
        78.3772
    ),

    "gachibowli": (
        17.4401,
        78.3489
    ),

    "jubilee hills": (
        17.4326,
        78.4071
    ),

    "banjara hills": (
        17.4156,
        78.4347
    ),

    "ameerpet": (
        17.4375,
        78.4483
    ),

    "sr nagar": (
        17.4448,
        78.4421
    ),

    "punjagutta": (
        17.4288,
        78.4512
    ),

    "somajiguda": (
        17.4239,
        78.4583
    ),

    "abids": (
        17.3909,
        78.4767
    ),

    "nampally": (
        17.3856,
        78.4597
    ),

    "charminar": (
        17.3616,
        78.4747
    ),

    "lb nagar": (
        17.3457,
        78.5522
    ),

    "uppal": (
        17.4010,
        78.5591
    ),

    "dilsukhnagar": (
        17.3687,
        78.5247
    ),

    "malakpet": (
        17.3731,
        78.5018
    ),

    "attapur": (
        17.3680,
        78.4300
    ),

    "mehdipatnam": (
        17.3956,
        78.4289
    ),

    "tolichowki": (
        17.3990,
        78.4112
    ),

    "madhapur": (
        17.4486,
        78.3908
    ),

    "kondapur": (
        17.4580,
        78.3635
    ),

    "financial district": (
        17.4239,
        78.3390
    ),

    "nanakramguda": (
        17.4239,
        78.3482
    ),

    "miyapur": (
        17.4969,
        78.3570
    ),

    "bachupally": (
        17.5500,
        78.3678
    ),

    "kompally": (
        17.5447,
        78.4876
    ),

    "alwal": (
        17.5009,
        78.5150
    ),

    "nacharam": (
        17.4297,
        78.5608
    ),

    "ecil": (
        17.4766,
        78.5700
    ),

    "kothapet": (
        17.3730,
        78.5532
    ),

    "hayathnagar": (
        17.3275,
        78.5930
    ),

    "chandanagar": (
        17.4950,
        78.3260
    ),

    "serilingampally": (
        17.4800,
        78.3200
    ),

    "malkajgiri": (
        17.4500,
        78.5350
    ),
}


# ==========================================================
# NORMALIZE LOCATION
# ==========================================================

def normalize_location(location):

    if not location:

        return ""

    return (
        str(location)
        .strip()
        .lower()
    )


# ==========================================================
# HAVERSINE DISTANCE
# ==========================================================
#
# Calculates straight-line distance between two
# latitude/longitude coordinates.
#
# A road-distance multiplier is applied because actual
# road routes are normally longer than straight-line
# distance.
#
# ==========================================================

def calculate_distance(
    latitude1,
    longitude1,
    latitude2,
    longitude2
):

    earth_radius = 6371


    latitude1 = math.radians(
        latitude1
    )

    latitude2 = math.radians(
        latitude2
    )

    latitude_difference = math.radians(
        latitude2 - latitude1
    )

    longitude_difference = math.radians(
        longitude2 - longitude1
    )


    a = (

        math.sin(
            latitude_difference / 2
        ) ** 2

        +

        math.cos(latitude1)
        *
        math.cos(latitude2)
        *
        math.sin(
            longitude_difference / 2
        ) ** 2

    )


    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )


    straight_line_distance = (
        earth_radius * c
    )


    # Approximate road-distance adjustment
    estimated_road_distance = (
        straight_line_distance * 1.25
    )


    return round(
        estimated_road_distance,
        2
    )


# ==========================================================
# ESTIMATE ROUTE DISTANCE
# ==========================================================

def estimate_route_distance(
    pickup_location,
    delivery_location
):

    pickup = normalize_location(
        pickup_location
    )

    destination = normalize_location(
        delivery_location
    )


    # ------------------------------------------------------
    # Same location
    # ------------------------------------------------------

    if pickup == destination:

        return 0.5


    pickup_coordinates = (
        LOCATION_COORDINATES.get(
            pickup
        )
    )

    destination_coordinates = (
        LOCATION_COORDINATES.get(
            destination
        )
    )


    # ------------------------------------------------------
    # Both locations known
    # ------------------------------------------------------

    if (
        pickup_coordinates
        and
        destination_coordinates
    ):

        return calculate_distance(

            pickup_coordinates[0],
            pickup_coordinates[1],

            destination_coordinates[0],
            destination_coordinates[1]

        )


    # ------------------------------------------------------
    # Unknown location
    # ------------------------------------------------------
    #
    # For locations that are not present in the
    # demonstration location database, use a reasonable
    # project-level estimated distance.
    #
    # This keeps the system usable for demo/testing.
    #
    # ------------------------------------------------------

    return 15.0


# ==========================================================
# LOAD ML MODEL
# ==========================================================

def load_ml_model():

    if not os.path.exists(
        MODEL_PATH
    ):

        return None


    try:

        model = joblib.load(
            MODEL_PATH
        )

        return model


    except Exception:

        return None


# ==========================================================
# PREDICT VEHICLE ENERGY EFFICIENCY
# ==========================================================

def predict_vehicle_efficiency(
    vehicle,
    model=None
):

    # ------------------------------------------------------
    # Load model only when necessary
    # ------------------------------------------------------

    if model is None:

        model = load_ml_model()


    if model is None:

        return None


    try:

        input_data = pd.DataFrame({

            "Model year": [
                vehicle.model_year
            ],

            "Make": [
                vehicle.make
            ],

            "Model": [
                vehicle.model_name
            ],

            "Vehicle class": [
                vehicle.vehicle_class
            ],

            "Motor (kW)": [
                vehicle.motor_kw
            ],

            "Recharge time (h)": [
                vehicle.recharge_time
            ],

        })


        prediction = model.predict(
            input_data
        )


        predicted_efficiency = float(
            prediction[0]
        )


        return predicted_efficiency


    except Exception:

        return None


# ==========================================================
# FIND BEST VEHICLE
# ==========================================================

def find_best_vehicle(
    package_weight,
    pickup_location=None,
    delivery_location=None
):

    # ------------------------------------------------------
    # Load ML model ONCE
    # ------------------------------------------------------

    model = load_ml_model()


    if model is None:

        return None


    # ------------------------------------------------------
    # Calculate estimated route distance
    # ------------------------------------------------------

    route_distance = estimate_route_distance(

        pickup_location,
        delivery_location

    )


    # ------------------------------------------------------
    # Get available vehicles
    # ------------------------------------------------------

    vehicles = Vehicle.objects.filter(
        status="AVAILABLE"
    )


    suitable_vehicles = []


    # ======================================================
    # CHECK AVAILABLE VEHICLES
    # ======================================================

    for vehicle in vehicles:

        # --------------------------------------------------
        # Read vehicle values safely
        # --------------------------------------------------

        try:

            load_capacity = float(
                vehicle.load_capacity or 0
            )

            current_battery = float(
                vehicle.current_battery or 0
            )

            range_per_charge = float(
                vehicle.range_per_charge or 0
            )

        except (
            TypeError,
            ValueError
        ):

            continue


        # ==================================================
        # LOAD CAPACITY CHECK
        # ==================================================

        if load_capacity < package_weight:

            continue


        # ==================================================
        # BATTERY CHECK
        # ==================================================

        if current_battery <= 0:

            continue


        # ==================================================
        # RANGE CHECK
        # ==================================================

        if range_per_charge <= 0:

            continue


        # ==================================================
        # CALCULATE USABLE RANGE
        # ==================================================
        #
        # Example:
        #
        # Full range = 400 km
        # Battery    = 75%
        #
        # Usable range = 300 km
        #
        # ==================================================

        usable_range = (

            range_per_charge
            *
            current_battery
            /
            100

        )


        # ==================================================
        # ROUTE FEASIBILITY CHECK
        # ==================================================

        if usable_range < route_distance:

            continue


        # ==================================================
        # ML PREDICTION
        # ==================================================

        predicted_efficiency = (
            predict_vehicle_efficiency(

                vehicle,
                model

            )
        )


        # ==================================================
        # SKIP IF ML PREDICTION FAILS
        # ==================================================

        if predicted_efficiency is None:

            continue


        # ==================================================
        # ESTIMATED ENERGY REQUIREMENT
        # ==================================================
        #
        # Energy = Distance / Efficiency
        #
        # ==================================================

        estimated_energy_required = (

            route_distance
            /
            predicted_efficiency

        )


        # ==================================================
        # BATTERY SCORE
        # ==================================================

        battery_score = (

            current_battery
            /
            100

        )


        battery_score = min(
            battery_score,
            1
        )


        # ==================================================
        # ML EFFICIENCY SCORE
        # ==================================================

        efficiency_score = min(

            predicted_efficiency
            /
            7,

            1

        )


        # ==================================================
        # RANGE SCORE
        # ==================================================
        #
        # Higher remaining range after the trip
        # receives a better score.
        #
        # ==================================================

        remaining_range = (

            usable_range
            -
            route_distance

        )


        if usable_range > 0:

            range_score = (

                remaining_range
                /
                usable_range

            )

        else:

            range_score = 0


        range_score = max(
            0,
            min(
                range_score,
                1
            )
        )


        # ==================================================
        # DISTANCE SCORE
        # ==================================================
        #
        # EVs that can complete the route with less
        # strain receive a better score.
        #
        # ==================================================

        if usable_range > 0:

            distance_score = min(

                route_distance
                /
                usable_range,

                1

            )

            distance_score = (
                1
                -
                distance_score
            )

        else:

            distance_score = 0


        distance_score = max(
            0,
            min(
                distance_score,
                1
            )
        )


        # ==================================================
        # LOAD SCORE
        # ==================================================

        load_usage = (

            package_weight
            /
            load_capacity

        )


        load_score = (

            1
            -
            min(
                load_usage,
                1
            )

        )


        # ==================================================
        # FINAL OPTIMIZATION SCORE
        # ==================================================
        #
        # Battery       = 25%
        # ML Efficiency = 30%
        # Range         = 20%
        # Distance      = 15%
        # Load          = 10%
        #
        # Total         = 100%
        #
        # ==================================================

        optimization_score = (

            battery_score
            *
            0.25

            +

            efficiency_score
            *
            0.30

            +

            range_score
            *
            0.20

            +

            distance_score
            *
            0.15

            +

            load_score
            *
            0.10

        )


        # ==================================================
        # STORE VEHICLE RESULT
        # ==================================================

        suitable_vehicles.append({

            "vehicle":
                vehicle,

            "predicted_efficiency":
                predicted_efficiency,

            "optimization_score":
                optimization_score,

            "route_distance":
                route_distance,

            "usable_range":
                usable_range,

            "estimated_energy_required":
                estimated_energy_required,

        })


    # ======================================================
    # NO SUITABLE VEHICLE
    # ======================================================

    if not suitable_vehicles:

        return None


    # ======================================================
    # SORT BY OPTIMIZATION SCORE
    # ======================================================

    suitable_vehicles.sort(

        key=lambda item:
            item[
                "optimization_score"
            ],

        reverse=True

    )


    # ======================================================
    # BEST VEHICLE
    # ======================================================

    return suitable_vehicles[0]