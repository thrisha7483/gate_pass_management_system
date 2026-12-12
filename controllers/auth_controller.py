import re

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)

from models.user_model import (
    find_user_by_email_or_employee_id,
    create_user,
    authenticate_user
)

auth = Blueprint("auth", __name__)


# =====================================
# EMPLOYEE REGISTRATION
# =====================================

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "GET":
        return render_template("register.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")
    employee_id = request.form.get("employee_id", "").strip()

    # Check required fields
    if not name or not email or not password or not employee_id:
        flash("All fields are required.", "error")
        return render_template("register.html")

    # Validate email
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):
        flash("Please enter a valid email address.", "error")
        return render_template("register.html")

    try:
        # Check existing email or employee ID
        existing_user = find_user_by_email_or_employee_id(
            email,
            employee_id
        )

        if existing_user:
            flash("Email already registered.", "error")
            return render_template("register.html")

        # Create employee account
        create_user(
            name,
            email,
            password,
            employee_id
        )

        flash(
            "Registration successful. Please login to continue.",
            "success"
        )

        return render_template("register.html")

    except Exception as error:
        print("Registration error:", error)

        flash(
            "Unable to connect to the database. Please try again.",
            "error"
        )

        return render_template("register.html")


# =====================================
# USER LOGIN
# =====================================

@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template("login.html")

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    # Check empty fields
    if not email or not password:
        flash("Email and password are required.", "error")
        return render_template("login.html")

    try:
        # Authenticate user
        user = authenticate_user(email, password)

        if user is None:
            flash("Invalid email or password.", "error")
            return render_template("login.html")

        # Clear previous session
        session.clear()

        # Store user details in session
        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        session["user_email"] = user["email"]
        session["user_role"] = user["role"]
        session["role"] = user["role"]

        # Redirect according to user role
        if user["role"] == "security_officer":
            return redirect(url_for("dashboard.security_officer"))

        elif user["role"] == "employee":
            return redirect(url_for("dashboard.employee"))

        session.clear()

        flash("Invalid user role.", "error")
        return render_template("login.html")

    except Exception as error:
        print("Login error:", error)

        flash(
            "Unable to process login. Please try again.",
            "error"
        )

        return render_template("login.html")


# =====================================
# USER LOGOUT
# =====================================

@auth.route("/logout")
def logout():

    # Clear all session data
    session.clear()

    session.modified = True

    return redirect(url_for("auth.login"))