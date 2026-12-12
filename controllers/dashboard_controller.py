from flask import Blueprint, render_template, session

from controllers.auth_helpers import (
    officer_required,
    employee_required
)

from models.officer_model import (
    get_officer_dashboard_stats,
    get_recent_gate_pass_requests
)

from models.employee_model import (
    get_employee_dashboard_stats,
    get_employee_current_gate_pass_requests
)


dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/officer/dashboard")
@officer_required
def security_officer():

    stats = get_officer_dashboard_stats()
    recent_requests = get_recent_gate_pass_requests()

    return render_template(
        "officer_dashboard.html",
        name=session.get("user_name"),
        stats=stats,
        recent_requests=recent_requests
    )


@dashboard.route("/employee/dashboard")
@employee_required
def employee():

    user_id = session.get("user_id")
    user_name = session.get("user_name") or "Employee"

    stats = get_employee_dashboard_stats(user_id)

    current_requests = get_employee_current_gate_pass_requests(
        user_id,
        limit=10
    )

    return render_template(
        "employee_dashboard.html",
        name=user_name,
        stats=stats,
        current_requests=current_requests
    )