from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib import messages
from django.contrib.auth.models import User

from django.views.decorators.cache import never_cache

from .models import UserDelivery
from .forms import UserDeliveryForm

# Central ML + vehicle optimization service
from admin_panel.services import find_best_vehicle


# ==========================================================
# USER HOME
# ==========================================================

def user_home(request):

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect(
                "admin_dashboard"
            )

        return redirect(
            "user_dashboard"
        )


    return render(

        request,

        "user/home.html"

    )


# ==========================================================
# USER REGISTER
# ==========================================================

@never_cache
def user_register(request):

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect(
                "admin_dashboard"
            )

        return redirect(
            "user_dashboard"
        )


    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()


        email = request.POST.get(
            "email",
            ""
        ).strip()


        password = request.POST.get(
            "password",
            ""
        )


        confirm_password = request.POST.get(
            "confirm_password",
            ""
        )


        if not username or not email or not password:

            messages.error(

                request,

                "Please fill in all fields."

            )


            return render(

                request,

                "user/register.html"

            )


        if password != confirm_password:

            messages.error(

                request,

                "Passwords do not match."

            )


            return render(

                request,

                "user/register.html"

            )


        if len(password) < 6:

            messages.error(

                request,

                "Password must contain at least 6 characters."

            )


            return render(

                request,

                "user/register.html"

            )


        if User.objects.filter(

            username=username

        ).exists():

            messages.error(

                request,

                "Username already exists."

            )


            return render(

                request,

                "user/register.html"

            )


        if User.objects.filter(

            email=email

        ).exists():

            messages.error(

                request,

                "Email already exists."

            )


            return render(

                request,

                "user/register.html"

            )


        user = User.objects.create_user(

            username=username,

            email=email,

            password=password

        )


        user.is_staff = False

        user.is_superuser = False

        user.save()


        messages.success(

            request,

            "Account created successfully. Please login."

        )


        return redirect(
            "user_login"
        )


    return render(

        request,

        "user/register.html"

    )


# ==========================================================
# USER LOGIN
# ==========================================================

@never_cache
def user_login(request):

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect(
                "admin_dashboard"
            )

        return redirect(
            "user_dashboard"
        )


    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()


        password = request.POST.get(
            "password",
            ""
        )


        user = authenticate(

            request,

            username=username,

            password=password

        )


        if user is not None:

            if user.is_staff:

                messages.error(

                    request,

                    "Please use the Admin Login."

                )


                return render(

                    request,

                    "user/login.html"

                )


            login(

                request,

                user

            )


            return redirect(
                "user_dashboard"
            )


        messages.error(

            request,

            "Invalid username or password."

        )


    return render(

        request,

        "user/login.html"

    )


# ==========================================================
# USER LOGOUT
# ==========================================================

def user_logout(request):

    logout(request)

    return redirect(
        "home"
    )


# ==========================================================
# USER DASHBOARD
# ==========================================================

@never_cache
def user_dashboard(request):

    if not request.user.is_authenticated:

        return redirect(
            "user_login"
        )


    if request.user.is_staff:

        return redirect(
            "admin_dashboard"
        )


    deliveries = UserDelivery.objects.filter(

        user=request.user

    ).order_by(
        "-created_at"
    )


    total_deliveries = deliveries.count()


    pending_deliveries = deliveries.filter(
        status="PENDING"
    ).count()


    assigned_deliveries = deliveries.filter(
        status="ASSIGNED"
    ).count()


    completed_deliveries = deliveries.filter(
        status="DELIVERED"
    ).count()


    context = {

        "total_deliveries":
            total_deliveries,

        "pending_deliveries":
            pending_deliveries,

        "assigned_deliveries":
            assigned_deliveries,

        "completed_deliveries":
            completed_deliveries,

        "recent_deliveries":
            deliveries[:5],

    }


    return render(

        request,

        "user/dashboard.html",

        context

    )


# ==========================================================
# REQUEST DELIVERY
# ==========================================================

def request_delivery(request):

    if not request.user.is_authenticated:

        return redirect(
            "user_login"
        )


    if request.user.is_staff:

        return redirect(
            "admin_dashboard"
        )


    if request.method == "POST":

        form = UserDeliveryForm(
            request.POST
        )


        if form.is_valid():

            delivery = form.save(
                commit=False
            )


            delivery.user = request.user


            package_weight = float(

                delivery.package_weight or 0

            )


            # ------------------------------------------------
            # GET USER ROUTE
            # ------------------------------------------------

            pickup_location = (

                delivery.pickup_location

            )


            delivery_location = (

                delivery.delivery_location

            )


            # ------------------------------------------------
            # INTELLIGENT EV SELECTION
            # ------------------------------------------------

            best_result = find_best_vehicle(

                package_weight,

                pickup_location,

                delivery_location

            )


            if best_result:

                selected_vehicle = (

                    best_result["vehicle"]

                )


                predicted_efficiency = (

                    best_result[
                        "predicted_efficiency"
                    ]

                )


                optimization_score = (

                    best_result[
                        "optimization_score"
                    ]

                )


                route_distance = (

                    best_result[
                        "route_distance"
                    ]

                )


                usable_range = (

                    best_result[
                        "usable_range"
                    ]

                )


                estimated_energy_required = (

                    best_result[
                        "estimated_energy_required"
                    ]

                )


                # ==========================================
                # SAVE DELIVERY INFORMATION
                # ==========================================

                delivery.status = "ASSIGNED"


                delivery.assigned_vehicle = (

                    selected_vehicle.vehicle_number

                )


                # ==========================================
                # SAVE ML RESULT
                # ==========================================

                delivery.predicted_efficiency = (

                    predicted_efficiency

                )


                # ==========================================
                # SAVE ROUTE DISTANCE
                # ==========================================

                delivery.route_distance = (

                    route_distance

                )


                # ==========================================
                # SAVE USABLE RANGE
                # ==========================================

                delivery.usable_range = (

                    usable_range

                )


                # ==========================================
                # SAVE ENERGY REQUIREMENT
                # ==========================================

                delivery.estimated_energy_required = (

                    estimated_energy_required

                )


                # ==========================================
                # SAVE OPTIMIZATION SCORE
                # ==========================================

                delivery.optimization_score = (

                    optimization_score

                )


                # ==========================================
                # SAVE DELIVERY
                # ==========================================

                delivery.save()


                # ==========================================
                # MARK VEHICLE AS IN USE
                # ==========================================

                selected_vehicle.status = "IN_USE"

                selected_vehicle.save()


                # ==========================================
                # SUCCESS MESSAGE
                # ==========================================

                messages.success(

                    request,

                    (

                        f"Delivery request #{delivery.id} "

                        f"was successfully processed. "

                        f"EV "

                        f"{selected_vehicle.vehicle_number} "

                        f"was automatically assigned. "

                        f"Estimated route distance: "

                        f"{route_distance:.2f} km. "

                        f"Predicted efficiency: "

                        f"{predicted_efficiency:.2f} km/kWh. "

                        f"Estimated energy required: "

                        f"{estimated_energy_required:.2f} kWh. "

                        f"Available range: "

                        f"{usable_range:.2f} km. "

                        f"Optimization score: "

                        f"{optimization_score:.3f}."

                    )

                )


            else:

                # ==========================================
                # NO SUITABLE EV
                # ==========================================

                delivery.status = "PENDING"

                delivery.assigned_vehicle = ""


                delivery.predicted_efficiency = None

                delivery.route_distance = None

                delivery.usable_range = None

                delivery.estimated_energy_required = None

                delivery.optimization_score = None


                delivery.save()


                messages.warning(

                    request,

                    (

                        f"Delivery request #{delivery.id} "

                        f"was submitted successfully, "

                        f"but no suitable EV is currently "

                        f"available for this route and "

                        f"package weight. "

                        f"The request is pending."

                    )

                )


            return redirect(
                "user_dashboard"
            )


    else:

        form = UserDeliveryForm()


    return render(

        request,

        "user/request_delivery.html",

        {
            "form":
                form
        }

    )


# ==========================================================
# MY DELIVERIES
# ==========================================================

def my_deliveries(request):

    if not request.user.is_authenticated:

        return redirect(
            "user_login"
        )


    if request.user.is_staff:

        return redirect(
            "admin_dashboard"
        )


    deliveries = UserDelivery.objects.filter(

        user=request.user

    ).order_by(
        "-created_at"
    )


    return render(

        request,

        "user/my_deliveries.html",

        {
            "deliveries":
                deliveries
        }

    )


# ==========================================================
# DELIVERY DETAIL
# ==========================================================

def delivery_detail(

    request,

    delivery_id

):

    if not request.user.is_authenticated:

        return redirect(
            "user_login"
        )


    if request.user.is_staff:

        return redirect(
            "admin_dashboard"
        )


    delivery = get_object_or_404(

        UserDelivery,

        id=delivery_id,

        user=request.user

    )


    return render(

        request,

        "user/delivery_detail.html",

        {
            "delivery":
                delivery
        }

    )