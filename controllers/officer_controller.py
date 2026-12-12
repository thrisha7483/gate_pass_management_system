
from flask import (
    Blueprint,
    render_template,
    session,
    request,
    redirect,
    url_for,
    flash
)

from controllers.auth_helpers import officer_required

from models.gate_pass_model import (
    validate_gate_pass_form,
    get_gate_pass_by_name,
    insert_gate_pass_record,
    get_gate_pass_records,
    get_gate_pass_by_id,
    get_gate_pass_by_name_for_other,
    update_gate_pass_record,
    gate_pass_has_active_workflow,
    delete_gate_pass_record
)

from models.officer_model import (
    get_all_gate_pass_requests,
    get_gate_pass_request_by_id,
    update_gate_pass_request_status,
    get_officer_request_history
)


officer = Blueprint("officer", __name__)


# =====================================
# GATE PASSES LIST
# =====================================

@officer.route("/officer/gate-passes")
@officer_required
def gate_passes():

    search = request.args.get("search", "").strip()
    type_filter = request.args.get("pass_type", "all")
    status_filter = request.args.get("status", "all")

    records = get_gate_pass_records(
        search,
        type_filter,
        status_filter
    )

    return render_template(
        "officer_gate_passes.html",
        name=session.get("user_name"),
        gate_passes=records,
        search=search,
        type_filter=type_filter,
        status_filter=status_filter
    )


# =====================================
# ADD GATE PASS
# =====================================

@officer.route(
    "/officer/gate-passes/add",
    methods=["GET", "POST"]
)
@officer_required
def add_gate_pass():

    if request.method == "POST":

        pass_name = request.form.get("pass_name", "").strip()
        pass_type = request.form.get("pass_type", "")
        validity_hours = request.form.get("validity_hours", "")
        status = request.form.get("status", "")

        errors = validate_gate_pass_form(
            pass_name,
            pass_type,
            validity_hours,
            status
        )

        if errors:
            for error in errors:
                flash(error, "error")

            return render_template(
                "officer_add_gate_pass.html",
                name=session.get("user_name")
            )

        existing_pass = get_gate_pass_by_name(pass_name)

        if existing_pass:
            flash("Gate pass name already exists.", "error")

            return render_template(
                "officer_add_gate_pass.html",
                name=session.get("user_name")
            )

        try:

            insert_gate_pass_record(
                pass_name,
                pass_type,
                validity_hours,
                status
            )

            flash("Gate pass added successfully.", "success")

            return redirect(url_for("officer.gate_passes"))

        except Exception:

            flash(
                "Unable to add gate pass. Please try again.",
                "error"
            )

    return render_template(
        "officer_add_gate_pass.html",
        name=session.get("user_name")
    )


# =====================================
# TASK 10: EDIT GATE PASS
# =====================================

@officer.route(
    "/officer/gate-passes/<int:gate_pass_id>/edit",
    methods=["GET", "POST"]
)
@officer_required
def edit_gate_pass(gate_pass_id):

    gate_pass = get_gate_pass_by_id(gate_pass_id)

    if gate_pass is None:
        flash("Gate pass not found.", "error")
        return redirect(url_for("officer.gate_passes"))

    if request.method == "POST":

        pass_name = request.form.get("pass_name", "").strip()
        pass_type = request.form.get("pass_type", "")
        validity_hours = request.form.get("validity_hours", "")
        status = request.form.get("status", "")

        errors = validate_gate_pass_form(
            pass_name,
            pass_type,
            validity_hours,
            status
        )

        if errors:
            for error in errors:
                flash(error, "error")

            return render_template(
                "officer_edit_gate_pass.html",
                name=session.get("user_name"),
                gate_pass=gate_pass
            )

        existing_pass = get_gate_pass_by_name_for_other(
            pass_name,
            gate_pass_id
        )

        if existing_pass:
            flash("Gate pass name already exists.", "error")

            return render_template(
                "officer_edit_gate_pass.html",
                name=session.get("user_name"),
                gate_pass=gate_pass
            )

        try:

            update_gate_pass_record(
                gate_pass_id,
                pass_name,
                pass_type,
                validity_hours,
                status
            )

            flash("Gate pass updated successfully.", "success")

            return redirect(url_for("officer.gate_passes"))

        except Exception:

            flash(
                "Unable to update gate pass. Please try again.",
                "error"
            )

            return render_template(
                "officer_edit_gate_pass.html",
                name=session.get("user_name"),
                gate_pass=gate_pass
            )

    return render_template(
        "officer_edit_gate_pass.html",
        name=session.get("user_name"),
        gate_pass=gate_pass
    )


# =====================================
# TASK 10: DELETE GATE PASS
# =====================================

@officer.route(
    "/officer/gate-passes/<int:gate_pass_id>/delete",
    methods=["POST"]
)
@officer_required
def delete_gate_pass(gate_pass_id):

    gate_pass = get_gate_pass_by_id(gate_pass_id)

    if gate_pass is None:
        flash("Gate pass not found.", "error")
        return redirect(url_for("officer.gate_passes"))

    if gate_pass_has_active_workflow(gate_pass_id):

        flash(
            "Cannot delete gate pass involved in an active request. "
            "Set status to Inactive instead.",
            "error"
        )

        return redirect(url_for("officer.gate_passes"))

    try:

        delete_gate_pass_record(gate_pass_id)

        flash("Gate pass deleted successfully.", "success")

    except Exception:

        flash(
            "Unable to delete gate pass. Please try again.",
            "error"
        )

    return redirect(url_for("officer.gate_passes"))


# =====================================
# TASK 13: VIEW EMPLOYEE REQUESTS
# =====================================

@officer.route("/officer/requests")
@officer_required
def requests():

    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "all")

    records = get_all_gate_pass_requests(
        search,
        status_filter
    )

    return render_template(
        "officer_requests.html",
        name=session.get("user_name"),
        requests=records,
        search=search,
        status_filter=status_filter
    )


# =====================================
# TASK 13: VIEW REQUEST DETAILS
# =====================================

@officer.route("/officer/requests/<int:request_id>")
@officer_required
def request_details(request_id):

    gate_request = get_gate_pass_request_by_id(request_id)

    if gate_request is None:
        flash("Gate pass request not found.", "error")
        return redirect(url_for("officer.requests"))

    return render_template(
        "officer_request_details.html",
        name=session.get("user_name"),
        gate_request=gate_request
    )


# =====================================
# TASK 13: APPROVE / REJECT REQUEST
# =====================================

@officer.route(
    "/officer/requests/<int:request_id>/update",
    methods=["POST"]
)
@officer_required
def update_request(request_id):

    new_status = request.form.get("status", "")

    if new_status not in ["Approved", "Rejected"]:
        flash("Invalid request status.", "error")
        return redirect(url_for("officer.requests"))

    gate_request = get_gate_pass_request_by_id(request_id)

    if gate_request is None:
        flash("Gate pass request not found.", "error")
        return redirect(url_for("officer.requests"))

    try:

        updated = update_gate_pass_request_status(
            request_id,
            new_status
        )

        if updated:
            flash(
                f"Gate pass request {new_status.lower()} successfully.",
                "success"
            )
        else:
            flash(
                "This request has already been processed or cannot be updated.",
                "error"
            )

    except Exception:

        flash(
            "Unable to update request. Please try again.",
            "error"
        )

    return redirect(
        url_for(
            "officer.request_details",
            request_id=request_id
        )
    )


# =====================================
# TASK 19: GATE PASS PROCESSING
# =====================================

@officer.route("/officer/processing")
@officer_required
def processing():

    records = get_all_gate_pass_requests(
        "",
        "Approved"
    )

    return render_template(
        "officer_processing.html",
        name=session.get("user_name"),
        requests=records
    )


# =====================================
# TASK 19: COMPLETE REQUEST
# =====================================

@officer.route(
    "/officer/requests/<int:request_id>/complete",
    methods=["POST"]
)
@officer_required
def complete_request(request_id):

    gate_request = get_gate_pass_request_by_id(request_id)

    if gate_request is None:
        flash("Gate pass request not found.", "error")
        return redirect(url_for("officer.processing"))

    try:

        updated = update_gate_pass_request_status(
            request_id,
            "Completed"
        )

        if updated:
            flash(
                "Gate pass request marked as completed.",
                "success"
            )
        else:
            flash(
                "Unable to complete this request. "
                "It may already have been processed.",
                "error"
            )

    except Exception:

        flash(
            "Unable to complete request. Please try again.",
            "error"
        )

    return redirect(url_for("officer.processing"))


# =====================================
# TASK 21: OFFICER REQUEST HISTORY
# =====================================

@officer.route("/officer/history")
@officer_required
def history():

    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "all")

    history_records = get_officer_request_history(
        search=search,
        status_filter=status_filter
    )

    return render_template(
        "officer_history.html",
        name=session.get("user_name"),
        history=history_records,
        search=search,
        status_filter=status_filter
    )