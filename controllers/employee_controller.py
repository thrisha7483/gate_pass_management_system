
from flask import (
    Blueprint,
    render_template,
    session,
    request,
    redirect,
    url_for,
    flash
)

from controllers.auth_helpers import employee_required

from models.employee_model import (
    get_available_gate_passes,
    get_available_gate_pass_by_id,
    submit_gate_pass_request,
    get_employee_requests,
    get_employee_request_history
)


employee = Blueprint("employee", __name__)


# =====================================
# TASK 12: EMPLOYEE GATE PASSES
# =====================================

@employee.route("/employee/gate-passes")
@employee_required
def gate_passes():

    search = request.args.get("search", "").strip()
    type_filter = request.args.get("type", "all")

    gate_passes = get_available_gate_passes(
        search=search,
        type_filter=type_filter
    )

    return render_template(
        "employee_gate_passes.html",
        name=session.get("user_name"),
        gate_passes=gate_passes,
        search=search,
        type_filter=type_filter
    )


# =====================================
# TASK 12: APPLY FOR GATE PASS
# =====================================

@employee.route(
    "/employee/apply/<int:gate_pass_id>",
    methods=["GET", "POST"]
)
@employee_required
def apply_gate_pass(gate_pass_id):

    gate_pass = get_available_gate_pass_by_id(gate_pass_id)

    if not gate_pass:
        flash("Gate pass is unavailable.", "error")
        return redirect(url_for("employee.gate_passes"))

    if request.method == "POST":

        reason = request.form.get("request_reason", "").strip()

        if not reason:
            flash("Please enter a request reason.", "error")

        elif len(reason) > 500:
            flash(
                "Request reason must not exceed 500 characters.",
                "error"
            )

        else:

            try:
                submit_gate_pass_request(
                    user_id=session.get("user_id"),
                    gate_pass_id=gate_pass_id,
                    request_reason=reason
                )

                flash(
                    "Gate pass request submitted successfully.",
                    "success"
                )

                return redirect(url_for("employee.requests"))

            except Exception:
                flash(
                    "Unable to submit request. Please try again.",
                    "error"
                )

    return render_template(
        "employee_request_gate_pass.html",
        name=session.get("user_name"),
        gate_pass=gate_pass
    )


# =====================================
# TASK 12: EMPLOYEE REQUESTS
# =====================================

@employee.route("/employee/requests")
@employee_required
def requests():

    employee_requests = get_employee_requests(
        session.get("user_id")
    )

    return render_template(
        "employee_requests.html",
        name=session.get("user_name"),
        requests=employee_requests
    )


# =====================================
# TASK 18: EMPLOYEE REQUEST HISTORY
# =====================================

@employee.route("/employee/history")
@employee_required
def history():

    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "all")

    history_records = get_employee_request_history(
        user_id=session.get("user_id"),
        search=search,
        status_filter=status_filter
    )

    return render_template(
        "employee_history.html",
        name=session.get("user_name"),
        history=history_records,
        search=search,
        status_filter=status_filter
    )