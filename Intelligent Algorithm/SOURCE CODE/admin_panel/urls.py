from django.urls import path

from . import views


urlpatterns = [

    # ======================================================
    # ADMIN LOGIN
    # ======================================================

    path(
        "",
        views.admin_login,
        name="admin_login"
    ),


    # ======================================================
    # ADMIN DASHBOARD
    # ======================================================

    path(
        "dashboard/",
        views.admin_dashboard,
        name="admin_dashboard"
    ),


    # ======================================================
    # ADMIN LOGOUT
    # ======================================================

    path(
        "logout/",
        views.admin_logout,
        name="admin_logout"
    ),


    # ======================================================
    # USER MANAGEMENT
    # ======================================================

    path(
        "users/",
        views.user_list,
        name="user_list"
    ),

    path(
        "users/<int:user_id>/",
        views.user_detail,
        name="user_detail"
    ),


    # ======================================================
    # VEHICLES
    # ======================================================

    path(
        "vehicles/",
        views.vehicle_list,
        name="vehicle_list"
    ),

    path(
        "vehicles/add/",
        views.vehicle_add,
        name="vehicle_add"
    ),

    path(
        "vehicles/edit/<int:vehicle_id>/",
        views.vehicle_edit,
        name="vehicle_edit"
    ),

    path(
        "vehicles/delete/<int:vehicle_id>/",
        views.vehicle_delete,
        name="vehicle_delete"
    ),


    # ======================================================
    # DELIVERIES
    # ======================================================

    path(
        "deliveries/",
        views.delivery_list,
        name="delivery_list"
    ),

    path(
        "deliveries/add/",
        views.delivery_add,
        name="delivery_add"
    ),

    path(
        "deliveries/edit/<int:delivery_id>/",
        views.delivery_edit,
        name="delivery_edit"
    ),

    path(
        "deliveries/delete/<int:delivery_id>/",
        views.delivery_delete,
        name="delivery_delete"
    ),


    # ======================================================
    # USER DELIVERY AI DETAILS
    # ======================================================

    path(
        "deliveries/user/<int:delivery_id>/",
        views.user_delivery_detail,
        name="user_delivery_detail"
    ),


    # ======================================================
    # CHARGING STATIONS
    # ======================================================

    path(
        "charging-stations/",
        views.charging_station_list,
        name="charging_station_list"
    ),

    path(
        "charging-stations/add/",
        views.charging_station_add,
        name="charging_station_add"
    ),

    path(
        "charging-stations/edit/<int:station_id>/",
        views.charging_station_edit,
        name="charging_station_edit"
    ),

    path(
        "charging-stations/delete/<int:station_id>/",
        views.charging_station_delete,
        name="charging_station_delete"
    ),

]