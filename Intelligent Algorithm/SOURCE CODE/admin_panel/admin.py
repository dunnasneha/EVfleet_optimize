from django.contrib import admin

from .models import (
    Vehicle,
    Delivery,
    ChargingStation,
)


# ==========================================================
# VEHICLE
# ==========================================================

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):

    list_display = (

        "vehicle_number",

        "vehicle_name",

        "vehicle_type",

        "battery_capacity",

        "current_battery",

        "range_per_charge",

        "load_capacity",

        "status",

    )

    list_filter = (
        "status",
        "vehicle_type",
    )

    search_fields = (
        "vehicle_number",
        "vehicle_name",
    )


# ==========================================================
# DELIVERY
# ==========================================================

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):

    list_display = (

        "delivery_id",

        "customer_name",

        "package_weight",

        "distance",

        "priority",

        "status",

        "created_at",

    )

    list_filter = (
        "status",
        "priority",
    )

    search_fields = (
        "delivery_id",
        "customer_name",
    )


# ==========================================================
# CHARGING STATION
# ==========================================================

@admin.register(ChargingStation)
class ChargingStationAdmin(admin.ModelAdmin):

    list_display = (

        "station_id",

        "station_name",

        "location",

        "number_of_chargers",

        "charging_rate",

        "status",

    )

    list_filter = (
        "status",
    )

    search_fields = (
        "station_id",
        "station_name",
        "location",
    )