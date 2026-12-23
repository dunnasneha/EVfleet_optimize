from django.urls import path

from . import views


# ==========================================================
# USER URLS
# ==========================================================

urlpatterns = [

    # ------------------------------------------------------
    # USER HOME
    # ------------------------------------------------------

    path(
        "",
        views.user_home,
        name="user_home"
    ),

    # ------------------------------------------------------
    # USER LOGIN
    # ------------------------------------------------------

    path(
        "login/",
        views.user_login,
        name="user_login"
    ),

    # ------------------------------------------------------
    # USER REGISTER
    # ------------------------------------------------------

    path(
        "register/",
        views.user_register,
        name="user_register"
    ),

    # ------------------------------------------------------
    # USER LOGOUT
    # ------------------------------------------------------

    path(
        "logout/",
        views.user_logout,
        name="user_logout"
    ),

    # ------------------------------------------------------
    # USER DASHBOARD
    # ------------------------------------------------------

    path(
        "dashboard/",
        views.user_dashboard,
        name="user_dashboard"
    ),

    # ------------------------------------------------------
    # REQUEST DELIVERY
    # ------------------------------------------------------

    path(
        "request-delivery/",
        views.request_delivery,
        name="request_delivery"
    ),

    # ------------------------------------------------------
    # MY DELIVERIES
    # ------------------------------------------------------

    path(
        "deliveries/",
        views.my_deliveries,
        name="my_deliveries"
    ),

    # ------------------------------------------------------
    # DELIVERY DETAILS
    # ------------------------------------------------------

    path(
        "delivery/<int:delivery_id>/",
        views.delivery_detail,
        name="delivery_detail"
    ),

]