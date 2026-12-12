from functools import wraps

from flask import session, redirect, url_for


# Check whether user is logged in
def is_logged_in():
    return "user_id" in session


# Check Security Officer role
def is_security_officer():
    return session.get("role") == "security_officer"


# Check Employee role
def is_employee():
    return session.get("role") == "employee"


# Protect Security Officer pages
def officer_required(view):

    @wraps(view)
    def wrapped(*args, **kwargs):

        if not is_logged_in():
            return redirect(url_for("auth.login"))

        if not is_security_officer():
            return redirect(url_for("dashboard.employee"))

        return view(*args, **kwargs)

    return wrapped


# Protect Employee pages
def employee_required(view):

    @wraps(view)
    def wrapped(*args, **kwargs):

        if not is_logged_in():
            return redirect(url_for("auth.login"))

        if not is_employee():
            return redirect(url_for("dashboard.security_officer"))

        return view(*args, **kwargs)

    return wrapped