from django.db import models


# ==========================================================
# VEHICLE
# ==========================================================

class Vehicle(models.Model):

    STATUS_CHOICES = [

        ("AVAILABLE", "Available"),

        ("IN_USE", "In Use"),

        ("CHARGING", "Charging"),

        ("MAINTENANCE", "Maintenance"),

    ]


    # ======================================================
    # DATASET INFORMATION
    # ======================================================

    vehicle_number = models.CharField(

        max_length=50,

        unique=True

    )


    vehicle_name = models.CharField(

        max_length=100

    )


    vehicle_type = models.CharField(

        max_length=50,

        default="Electric Vehicle"

    )


    # ======================================================
    # ML DATASET FIELDS
    # ======================================================

    model_year = models.IntegerField(

        default=2024

    )


    make = models.CharField(

        max_length=100,

        default="Unknown"

    )


    model_name = models.CharField(

        max_length=100,

        default="Unknown"

    )


    vehicle_class = models.CharField(

        max_length=100,

        default="Unknown"

    )


    motor_kw = models.FloatField(

        default=0

    )


    recharge_time = models.FloatField(

        default=0

    )


    # ======================================================
    # FLEET INFORMATION
    # ======================================================

    battery_capacity = models.FloatField(

        default=0

    )


    current_battery = models.FloatField(

        default=100

    )


    range_per_charge = models.FloatField(

        default=0

    )


    load_capacity = models.FloatField(

        default=0

    )


    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default="AVAILABLE"

    )


    # ======================================================
    # TIMESTAMPS
    # ======================================================

    created_at = models.DateTimeField(

        auto_now_add=True

    )


    updated_at = models.DateTimeField(

        auto_now=True

    )


    # ======================================================
    # STRING REPRESENTATION
    # ======================================================

    def __str__(self):

        return self.vehicle_number


# ==========================================================
# ADMIN DELIVERY
# ==========================================================

class Delivery(models.Model):

    STATUS_CHOICES = [

        ("PENDING", "Pending"),

        ("ASSIGNED", "Assigned"),

        ("IN_TRANSIT", "In Transit"),

        ("DELIVERED", "Delivered"),

        ("CANCELLED", "Cancelled"),

    ]


    PRIORITY_CHOICES = [

        ("LOW", "Low"),

        ("MEDIUM", "Medium"),

        ("HIGH", "High"),

    ]


    delivery_id = models.CharField(

        max_length=50,

        unique=True

    )


    customer_name = models.CharField(

        max_length=150

    )


    package_weight = models.FloatField(

        default=0

    )


    distance = models.FloatField(

        default=0

    )


    priority = models.CharField(

        max_length=20,

        choices=PRIORITY_CHOICES,

        default="MEDIUM"

    )


    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default="PENDING"

    )


    created_at = models.DateTimeField(

        auto_now_add=True

    )


    updated_at = models.DateTimeField(

        auto_now=True

    )


    def __str__(self):

        return self.delivery_id


# ==========================================================
# CHARGING STATION
# ==========================================================

class ChargingStation(models.Model):

    STATUS_CHOICES = [

        ("AVAILABLE", "Available"),

        ("OCCUPIED", "Occupied"),

        ("OUT_OF_SERVICE", "Out of Service"),

    ]


    station_id = models.CharField(

        max_length=50,

        unique=True

    )


    station_name = models.CharField(

        max_length=150

    )


    location = models.CharField(

        max_length=255

    )


    latitude = models.FloatField(

        default=0

    )


    longitude = models.FloatField(

        default=0

    )


    number_of_chargers = models.PositiveIntegerField(

        default=1

    )


    charging_rate = models.FloatField(

        default=0

    )


    status = models.CharField(

        max_length=30,

        choices=STATUS_CHOICES,

        default="AVAILABLE"

    )


    created_at = models.DateTimeField(

        auto_now_add=True

    )


    updated_at = models.DateTimeField(

        auto_now=True

    )


    def __str__(self):

        return self.station_id