from django import forms

from .models import UserDelivery


class UserDeliveryForm(forms.ModelForm):

    class Meta:

        model = UserDelivery

        fields = [
            "pickup_location",
            "delivery_location",
            "package_weight",
        ]

        widgets = {

            "pickup_location": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter pickup location"
                }
            ),

            "delivery_location": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter delivery location"
                }
            ),

            "package_weight": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter package weight",
                    "step": "0.1",
                    "min": "0.1"
                }
            ),
        }

    def clean_package_weight(self):

        weight = self.cleaned_data.get(
            "package_weight"
        )

        if weight is None or weight <= 0:

            raise forms.ValidationError(
                "Package weight must be greater than 0."
            )

        return weight