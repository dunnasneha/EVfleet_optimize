from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth import authenticate, login, logout

from django.contrib import messages

from django.contrib.auth.models import User

from django.db.models import Count

from django.views.decorators.cache import never_cache

from .models import (
    Vehicle,
    Delivery,
    ChargingStation,
)

from .forms import (
    VehicleForm,
    DeliveryForm,
    ChargingStationForm,
)

from user_panel.models import UserDelivery


# ==========================================================
# ADMIN LOGIN
# ==========================================================

@never_cache
def admin_login(request):

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect("admin_dashboard")

        return redirect("user_home")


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


        if user is not None and user.is_staff:

            login(
                request,
                user
            )

            return redirect(
                "admin_dashboard"
            )


        messages.error(

            request,

            "Invalid admin username or password."

        )


    return render(

        request,

        "admin/login.html"

    )


# ==========================================================
# ADMIN DASHBOARD
# ==========================================================

@never_cache
def admin_dashboard(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    # ======================================================
    # USER STATISTICS
    # ======================================================

    total_users = User.objects.filter(
        is_staff=False
    ).count()


    # ======================================================
    # VEHICLE STATISTICS
    # ======================================================

    total_vehicles = Vehicle.objects.count()


    available_vehicles = Vehicle.objects.filter(
        status="AVAILABLE"
    ).count()


    # ======================================================
    # DELIVERY STATISTICS
    # ======================================================

    total_admin_deliveries = Delivery.objects.count()

    total_user_deliveries = UserDelivery.objects.count()


    total_deliveries = (
        total_admin_deliveries
        +
        total_user_deliveries
    )


    # ======================================================
    # PENDING DELIVERIES
    # ======================================================

    admin_pending_deliveries = Delivery.objects.filter(
        status="PENDING"
    ).count()


    user_pending_deliveries = UserDelivery.objects.filter(
        status="PENDING"
    ).count()


    pending_deliveries = (
        admin_pending_deliveries
        +
        user_pending_deliveries
    )


    # ======================================================
    # COMPLETED / DELIVERED DELIVERIES
    # ======================================================

    admin_completed_deliveries = Delivery.objects.filter(
        status="DELIVERED"
    ).count()


    user_completed_deliveries = UserDelivery.objects.filter(
        status="DELIVERED"
    ).count()


    completed_deliveries = (
        admin_completed_deliveries
        +
        user_completed_deliveries
    )


    # ======================================================
    # ASSIGNED DELIVERIES
    # ======================================================

    admin_assigned_deliveries = Delivery.objects.filter(
        status="ASSIGNED"
    ).count()


    user_assigned_deliveries = UserDelivery.objects.filter(
        status="ASSIGNED"
    ).count()


    assigned_deliveries = (
        admin_assigned_deliveries
        +
        user_assigned_deliveries
    )


    # ======================================================
    # CHARGING STATIONS
    # ======================================================

    charging_stations = ChargingStation.objects.count()


    # ======================================================
    # RECENT USER DELIVERY REQUESTS
    # ======================================================

    recent_user_deliveries = (

        UserDelivery.objects

        .select_related("user")

        .order_by(
            "-created_at"
        )[:15]

    )


    # ======================================================
    # DASHBOARD CONTEXT
    # ======================================================

    context = {

        "total_users":
            total_users,

        "total_vehicles":
            total_vehicles,

        "available_vehicles":
            available_vehicles,

        "total_deliveries":
            total_deliveries,

        "pending_deliveries":
            pending_deliveries,

        "completed_deliveries":
            completed_deliveries,

        "assigned_deliveries":
            assigned_deliveries,

        "charging_stations":
            charging_stations,

        "recent_user_deliveries":
            recent_user_deliveries,

    }


    return render(

        request,

        "admin/dashboard.html",

        context

    )


# ==========================================================
# ADMIN LOGOUT
# ==========================================================

def admin_logout(request):

    logout(request)

    return redirect(
        "home"
    )


# ==========================================================
# USER MANAGEMENT
# ==========================================================

def user_list(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    users = (

        User.objects

        .filter(
            is_staff=False
        )

        .annotate(

            request_count=Count(

                "userdelivery",

                distinct=True

            )

        )

        .order_by(
            "-date_joined"
        )

    )


    total_users = users.count()


    users_with_requests = users.filter(
        request_count__gt=0
    ).count()


    total_requests = UserDelivery.objects.count()


    context = {

        "users":
            users,

        "total_users":
            total_users,

        "users_with_requests":
            users_with_requests,

        "total_requests":
            total_requests,

    }


    return render(

        request,

        "admin/users.html",

        context

    )


# ==========================================================
# USER DETAIL / ACTIVITY
# ==========================================================

def user_detail(request, user_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    user = get_object_or_404(

        User,

        id=user_id,

        is_staff=False

    )


    deliveries = (

        UserDelivery.objects

        .filter(
            user=user
        )

        .order_by(
            "-created_at"
        )

    )


    total_requests = deliveries.count()


    assigned_requests = deliveries.filter(
        status="ASSIGNED"
    ).count()


    pending_requests = deliveries.filter(
        status="PENDING"
    ).count()


    completed_requests = deliveries.filter(
        status="DELIVERED"
    ).count()


    ai_analyzed_requests = deliveries.filter(
        predicted_efficiency__isnull=False
    ).count()


    context = {

        "user":
            user,

        "deliveries":
            deliveries,

        "total_requests":
            total_requests,

        "assigned_requests":
            assigned_requests,

        "pending_requests":
            pending_requests,

        "completed_requests":
            completed_requests,

        "ai_analyzed_requests":
            ai_analyzed_requests,

    }


    return render(

        request,

        "admin/user_detail.html",

        context

    )


# ==========================================================
# VEHICLE LIST
# ==========================================================

def vehicle_list(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    vehicles = Vehicle.objects.all().order_by(
        "-id"
    )


    return render(

        request,

        "admin/vehicles.html",

        {
            "vehicles": vehicles
        }

    )


# ==========================================================
# ADD VEHICLE
# ==========================================================

def vehicle_add(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    if request.method == "POST":

        form = VehicleForm(
            request.POST
        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Vehicle added successfully."

            )


            return redirect(
                "vehicle_list"
            )


    else:

        form = VehicleForm()


    return render(

        request,

        "admin/vehicle_form.html",

        {
            "form": form,

            "title":
                "Add Vehicle"
        }

    )


# ==========================================================
# EDIT VEHICLE
# ==========================================================

def vehicle_edit(request, vehicle_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    vehicle = get_object_or_404(

        Vehicle,

        id=vehicle_id

    )


    if request.method == "POST":

        form = VehicleForm(

            request.POST,

            instance=vehicle

        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Vehicle updated successfully."

            )


            return redirect(
                "vehicle_list"
            )


    else:

        form = VehicleForm(

            instance=vehicle

        )


    return render(

        request,

        "admin/vehicle_form.html",

        {
            "form": form,

            "title":
                "Edit Vehicle"
        }

    )


# ==========================================================
# DELETE VEHICLE
# ==========================================================

def vehicle_delete(request, vehicle_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    vehicle = get_object_or_404(

        Vehicle,

        id=vehicle_id

    )


    if request.method == "POST":

        vehicle.delete()


        messages.success(

            request,

            "Vehicle deleted successfully."

        )


        return redirect(
            "vehicle_list"
        )


    return render(

        request,

        "admin/vehicle_delete.html",

        {
            "vehicle":
                vehicle
        }

    )


# ==========================================================
# DELIVERY LIST
# ==========================================================

def delivery_list(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    admin_deliveries = list(

        Delivery.objects.all()

    )


    user_deliveries = list(

        UserDelivery.objects

        .select_related("user")

        .all()

    )


    deliveries = (

        admin_deliveries

        +

        user_deliveries

    )


    deliveries.sort(

        key=lambda delivery:
            delivery.created_at,

        reverse=True

    )


    return render(

        request,

        "admin/deliveries.html",

        {
            "deliveries":
                deliveries
        }

    )


# ==========================================================
# ADMIN USER DELIVERY DETAIL
# ==========================================================

def user_delivery_detail(

    request,

    delivery_id

):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    delivery = get_object_or_404(

        UserDelivery.objects.select_related(
            "user"
        ),

        id=delivery_id

    )


    assigned_vehicle = None


    if delivery.assigned_vehicle:

        assigned_vehicle = Vehicle.objects.filter(

            vehicle_number=
                delivery.assigned_vehicle

        ).first()


    context = {

        "delivery":
            delivery,

        "assigned_vehicle":
            assigned_vehicle,

    }


    return render(

        request,

        "admin/user_delivery_detail.html",

        context

    )


# ==========================================================
# ADD DELIVERY
# ==========================================================

def delivery_add(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    if request.method == "POST":

        form = DeliveryForm(
            request.POST
        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Delivery added successfully."

            )


            return redirect(
                "delivery_list"
            )


    else:

        form = DeliveryForm()


    return render(

        request,

        "admin/delivery_form.html",

        {
            "form":
                form,

            "title":
                "Add Delivery"
        }

    )


# ==========================================================
# EDIT DELIVERY
# ==========================================================

def delivery_edit(request, delivery_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    delivery = get_object_or_404(

        Delivery,

        id=delivery_id

    )


    if request.method == "POST":

        form = DeliveryForm(

            request.POST,

            instance=delivery

        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Delivery updated successfully."

            )


            return redirect(
                "delivery_list"
            )


    else:

        form = DeliveryForm(

            instance=delivery

        )


    return render(

        request,

        "admin/delivery_form.html",

        {
            "form":
                form,

            "title":
                "Edit Delivery"
        }

    )


# ==========================================================
# DELETE DELIVERY
# ==========================================================

def delivery_delete(request, delivery_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    delivery = get_object_or_404(

        Delivery,

        id=delivery_id

    )


    if request.method == "POST":

        delivery.delete()


        messages.success(

            request,

            "Delivery deleted successfully."

        )


        return redirect(
            "delivery_list"
        )


    return render(

        request,

        "admin/delivery_delete.html",

        {
            "delivery":
                delivery
        }

    )


# ==========================================================
# CHARGING STATION LIST
# ==========================================================

def charging_station_list(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    stations = ChargingStation.objects.all().order_by(
        "-id"
    )


    return render(

        request,

        "admin/charging_stations.html",

        {
            "stations":
                stations
        }

    )


# ==========================================================
# ADD CHARGING STATION
# ==========================================================

def charging_station_add(request):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    if request.method == "POST":

        form = ChargingStationForm(
            request.POST
        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Charging station added successfully."

            )


            return redirect(
                "charging_station_list"
            )


    else:

        form = ChargingStationForm()


    return render(

        request,

        "admin/charging_station_form.html",

        {
            "form":
                form,

            "title":
                "Add Charging Station"
        }

    )


# ==========================================================
# EDIT CHARGING STATION
# ==========================================================

def charging_station_edit(request, station_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    station = get_object_or_404(

        ChargingStation,

        id=station_id

    )


    if request.method == "POST":

        form = ChargingStationForm(

            request.POST,

            instance=station

        )


        if form.is_valid():

            form.save()


            messages.success(

                request,

                "Charging station updated successfully."

            )


            return redirect(
                "charging_station_list"
            )


    else:

        form = ChargingStationForm(

            instance=station

        )


    return render(

        request,

        "admin/charging_station_form.html",

        {
            "form":
                form,

            "title":
                "Edit Charging Station"
        }

    )


# ==========================================================
# DELETE CHARGING STATION
# ==========================================================

def charging_station_delete(request, station_id):

    if not request.user.is_authenticated:

        return redirect(
            "admin_login"
        )


    if not request.user.is_staff:

        return redirect(
            "user_home"
        )


    station = get_object_or_404(

        ChargingStation,

        id=station_id

    )


    if request.method == "POST":

        station.delete()


        messages.success(

            request,

            "Charging station deleted successfully."

        )


        return redirect(
            "charging_station_list"
        )


    return render(

        request,

        "admin/charging_station_delete.html",

        {
            "station":
                station
        }

    )