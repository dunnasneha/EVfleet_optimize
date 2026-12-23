from django import forms

from .models import (
    Vehicle,
    Delivery,
    ChargingStation
)


# ==========================================================
# VEHICLE FORM
# ==========================================================

class VehicleForm(forms.ModelForm):

    class Meta:

        model = Vehicle

        fields = [
            "vehicle_number",
            "vehicle_name",
            "vehicle_type",
            "battery_capacity",
            "current_battery",
            "range_per_charge",
            "load_capacity",
            "status",
        ]

        widgets = {

            "vehicle_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter vehicle number"
                }
            ),

            "vehicle_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter vehicle name"
                }
            ),

            "vehicle_type": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Electric Vehicle"
                }
            ),

            "battery_capacity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Battery capacity"
                }
            ),

            "current_battery": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Current battery percentage"
                }
            ),

            "range_per_charge": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Range per charge"
                }
            ),

            "load_capacity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Load capacity"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),
        }


# ==========================================================
# ADMIN DELIVERY FORM
# ==========================================================

class DeliveryForm(forms.ModelForm):

    class Meta:

        model = Delivery

        fields = [
            "delivery_id",
            "customer_name",
            "package_weight",
            "distance",
            "priority",
            "status",
        ]

        widgets = {

            "delivery_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter delivery ID"
                }
            ),

            "customer_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter customer name"
                }
            ),

            "package_weight": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Package weight"
                }
            ),

            "distance": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Distance in km"
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),
        }


# ==========================================================
# CHARGING STATION FORM
# ==========================================================

class ChargingStationForm(forms.ModelForm):

    class Meta:

        model = ChargingStation

        fields = [
            "station_id",
            "station_name",
            "location",
            "latitude",
            "longitude",
            "number_of_chargers",
            "charging_rate",
            "status",
        ]

        widgets = {

            "station_id": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter station ID"
                }
            ),

            "station_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter station name"
                }
            ),

            "location": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter station location"
                }
            ),

            "latitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.000001",
                    "placeholder": "Latitude"
                }
            ),

            "longitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.000001",
                    "placeholder": "Longitude"
                }
            ),

            "number_of_chargers": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": "1",
                    "placeholder": "Number of chargers"
                }
            ),

            "charging_rate": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.01",
                    "placeholder": "Charging rate"
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-control"
                }
            ),
        }