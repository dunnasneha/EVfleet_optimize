INTELLIGENT EV FLEET OPTIMIZATION

PROJECT OVERVIEW

This project is a Django-based Intelligent EV Fleet Optimization System.

It provides: - Admin management panel - User registration and login - EV
vehicle management - Delivery request management - Automatic EV
assignment - EV energy-efficiency prediction using Machine Learning -
Route distance and energy estimation - Optimization score - Charging
station management - User delivery tracking - AI/ML analysis for
delivery requests

DJANGO MODULES

The project contains exactly two Django applications:

1.  admin_panel
2.  user_panel

The ML and optimization logic is handled through service logic and is
not a separate Django application.

PROJECT STRUCTURE

ev_fleet_system/ | |– admin_panel/ |– user_panel/ |– config/ |–
templates/ |– dataset/ | |– EV_Energy_Efficiency_Dataset.csv | |–
ev_energy_efficiency_model.pkl |– db.sqlite3 |– manage.py |– venv/
(optional if supplied with the project) | |– train_model.py (if
included) |– test_model.py (if included)

IMPORTANT FILES

manage.py Main Django project command file.

config/ Contains Django project settings and URL configuration.

admin_panel/ Contains administrator login, dashboard, vehicle
management, delivery management, charging station management, and user
activity.

user_panel/ Contains user registration, login, dashboard, delivery
requests, delivery history, and delivery details.

dataset/ Contains the EV dataset and the trained Machine Learning model.

db.sqlite3 Contains the current project database, including existing
users, vehicles, deliveries, and other saved project data.

Machine Learning Model

Algorithm: Random Forest

Dataset: EV Energy Efficiency Dataset

Dataset Records: 1,197

Training Records: 957

Testing Records: 240

Model Performance: R² Score: 0.9178 MAE: 0.1672

Predicted value: Energy Efficiency (km/kWh)

HOW TO RUN THE PROJECT

STEP 1 - Open the project folder

Open Command Prompt or VS Code Terminal and move into the project
folder.

Example:

cd path_fleet_system

STEP 2 - Create a virtual environment

If the project was supplied with a working venv folder, you can use it.

If venv is not included or does not work on your computer, create a new
one:

python -m venv venv

STEP 3 - Activate the virtual environment

Windows:

venv

STEP 4 - Install required packages

Install Django and the required Machine Learning/data packages:

pip install django pandas numpy scikit-learn joblib

If a requirements.txt file is supplied with the project, use:

pip install -r requirements.txt

STEP 5 - Start the Django project

Run:

python manage.py runserver

STEP 6 - Open the website

Open a browser and go to:

http://127.0.0.1:8000/

IMPORTANT

The project already contains db.sqlite3.

Keep db.sqlite3 if you want to preserve the existing project data,
including registered users, vehicles, deliveries, and other records.

Do not delete the dataset folder because the trained ML model is stored
there.

The file:

dataset/ev_energy_efficiency_model.pkl

is required for the trained ML prediction functionality.

ADMIN LOGIN

Use the existing administrator account provided with the project
database.

Admin panel:

http://127.0.0.1:8000/admin/

USER PORTAL

User portal:

http://127.0.0.1:8000/user/

MAIN FEATURES

ADMIN: - Admin login - Admin dashboard - Registered users - User
activity - Vehicle management - Delivery management - Charging station
management - AI delivery analysis - Add/Edit/Delete operations

USER: - User registration - User login - User dashboard - Request
delivery - Automatic EV assignment - My deliveries - Delivery details -
ML efficiency prediction - Optimization score - Assigned EV information

AUTHENTICATION FLOW

Main Home | +– Admin Login | | | +– Admin Dashboard | | | +– Logout ->
Main Home | +– User Portal | +– User Login | +– User Dashboard | +–
Logout -> Main Home

DELIVERY OPTIMIZATION FLOW

User enters: - Pickup location - Destination - Package weight

The system then: 1. Processes the delivery request. 2. Calculates the
route distance. 3. Uses the trained ML model to predict EV efficiency.
4. Evaluates available EVs. 5. Calculates estimated energy requirement.
6. Calculates an optimization score. 7. Automatically selects the most
suitable EV. 8. Saves the delivery and optimization details. 9. Displays
the result to the user.

TROUBLESHOOTING

If Django is not recognized: Make sure the virtual environment is
activated.

If the virtual environment is not working: Create a new virtual
environment and install the required packages.

If database-related errors occur: Make sure db.sqlite3 is present in the
main project folder.

If ML prediction does not work: Make sure this file exists:

    dataset/ev_energy_efficiency_model.pkl

If the server does not start: Run:

    python manage.py check

    Then run:

    python manage.py runserver

DATABASE NOTE

For the supplied project version, db.sqlite3 is included intentionally.

If you create a fresh database instead, the existing users and project
records will not be available.

Only run migrations when required:

python manage.py migrate

DEVELOPMENT NOTE

pycache folders and .pyc files are automatically generated by Python.
They are not required to distribute the source code and can be recreated
automatically when the project runs.

The venv folder is a Python environment. It may be included when sharing
the project, but a new virtual environment can also be created on
another computer if the supplied environment is incompatible.

PROJECT PURPOSE

The purpose of this project is to demonstrate how Django, Machine
Learning, EV data, and optimization logic can be combined to build an
intelligent electric vehicle fleet management and delivery optimization
system.

END OF README
