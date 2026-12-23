from django.contrib import admin

from .models import UserDelivery


# ==========================================================
# USER DELIVERY ADMIN
# ==========================================================

@admin.register(UserDelivery)
class UserDeliveryAdmin(admin.ModelAdmin):

    # ------------------------------------------------------
    # COLUMNS SHOWN IN ADMIN
    # ------------------------------------------------------

    list_display = (
        "id",
        "user",
        "pickup_location",
        "delivery_location",
        "package_weight",
        "status",
        "assigned_vehicle",
        "created_at",
    )

    # ------------------------------------------------------
    # FILTER OPTIONS
    # ------------------------------------------------------

    list_filter = (
        "status",
        "created_at",
    )

    # ------------------------------------------------------
    # SEARCH
    # ------------------------------------------------------

    search_fields = (
        "pickup_location",
        "delivery_location",
        "assigned_vehicle",
        "user__username",
    )

    # ------------------------------------------------------
    # DEFAULT ORDER
    # ------------------------------------------------------

    ordering = (
        "-created_at",
    )

    # ------------------------------------------------------
    # READ-ONLY FIELDS
    # ------------------------------------------------------

    readonly_fields = (
        "created_at",
        "updated_at",
    )