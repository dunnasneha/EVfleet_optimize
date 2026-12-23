from django.db import models
from django.contrib.auth.models import User


# ==========================================================
# USER DELIVERY
# ==========================================================

class UserDelivery(models.Model):

    STATUS_CHOICES = [

        ("PENDING", "Pending"),

        ("ASSIGNED", "Assigned"),

        ("DELIVERED", "Delivered"),

    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    pickup_location = models.CharField(
        max_length=200
    )

    delivery_location = models.CharField(
        max_length=200
    )

    package_weight = models.FloatField(
        default=1
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    assigned_vehicle = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    # ======================================================
    # ML PREDICTION RESULT
    # ======================================================

    predicted_efficiency = models.FloatField(
        blank=True,
        null=True
    )

    # ======================================================
    # ROUTE DISTANCE
    # ======================================================

    route_distance = models.FloatField(
        blank=True,
        null=True
    )

    # ======================================================
    # EV USABLE RANGE
    # ======================================================

    usable_range = models.FloatField(
        blank=True,
        null=True
    )

    # ======================================================
    # ESTIMATED ENERGY REQUIRED
    # ======================================================

    estimated_energy_required = models.FloatField(
        blank=True,
        null=True
    )

    # ======================================================
    # OPTIMIZATION RESULT
    # ======================================================

    optimization_score = models.FloatField(
        blank=True,
        null=True
    )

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

        return (
            f"{self.pickup_location} → "
            f"{self.delivery_location}"
        )