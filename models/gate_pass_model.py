from models.db_helpers import (
    fetch_one,
    fetch_all,
    insert_record,
    update_record,
    delete_record
)


ALLOWED_PASS_TYPES = [
    "Temporary",
    "Permanent",
    "Visitor Escort",
    "Material",
    "Other"
]

ALLOWED_STATUSES = ["Active", "Inactive"]


def validate_gate_pass_form(pass_name, pass_type, validity_hours, status):

    errors = []

    pass_name = (pass_name or "").strip()

    if not pass_name:
        errors.append("Pass name is required.")
    elif len(pass_name) > 100:
        errors.append("Pass name must not exceed 100 characters.")

    if pass_type not in ALLOWED_PASS_TYPES:
        errors.append("Please select a valid pass type.")

    try:
        hours = int(validity_hours)
        if hours <= 0:
            errors.append("Validity hours must be greater than zero.")
    except (TypeError, ValueError):
        errors.append("Validity hours must be a valid number.")

    if status not in ALLOWED_STATUSES:
        errors.append("Please select a valid status.")

    return errors


def get_gate_pass_by_name(pass_name):

    query = """
        SELECT *
        FROM gate_passes
        WHERE LOWER(pass_name) = LOWER(:pass_name)
        LIMIT 1
    """

    return fetch_one(
        query,
        {"pass_name": pass_name.strip()}
    )


def insert_gate_pass_record(pass_name, pass_type, validity_hours, status):

    query = """
        INSERT INTO gate_passes
        (pass_name, pass_type, validity_hours, status)
        VALUES
        (:pass_name, :pass_type, :validity_hours, :status)
    """

    return insert_record(
        query,
        {
            "pass_name": pass_name.strip(),
            "pass_type": pass_type,
            "validity_hours": int(validity_hours),
            "status": status
        }
    )


def get_gate_pass_records(search="", type_filter="all", status_filter="all"):

    query = """
        SELECT id, pass_name, pass_type, validity_hours, status
        FROM gate_passes
        WHERE 1=1
    """

    params = {}

    if search:
        query += """
            AND (
                LOWER(pass_name) LIKE LOWER(:search)
                OR LOWER(pass_type) LIKE LOWER(:search)
            )
        """
        params["search"] = f"%{search.strip()}%"

    if type_filter != "all":
        query += " AND pass_type = :type_filter"
        params["type_filter"] = type_filter

    if status_filter != "all":
        query += " AND status = :status_filter"
        params["status_filter"] = status_filter

    query += " ORDER BY id ASC"

    return fetch_all(query, params)


# TASK 10: Get gate pass by ID

def get_gate_pass_by_id(gate_pass_id):

    query = """
        SELECT id, pass_name, pass_type, validity_hours, status
        FROM gate_passes
        WHERE id = :gate_pass_id
        LIMIT 1
    """

    return fetch_one(
        query,
        {"gate_pass_id": gate_pass_id}
    )


# TASK 10: Check duplicate name excluding current record

def get_gate_pass_by_name_for_other(pass_name, gate_pass_id):

    query = """
        SELECT id, pass_name
        FROM gate_passes
        WHERE LOWER(pass_name) = LOWER(:pass_name)
        AND id != :gate_pass_id
        LIMIT 1
    """

    return fetch_one(
        query,
        {
            "pass_name": pass_name.strip(),
            "gate_pass_id": gate_pass_id
        }
    )


# TASK 10: Update gate pass record

def update_gate_pass_record(
    gate_pass_id,
    pass_name,
    pass_type,
    validity_hours,
    status
):

    query = """
        UPDATE gate_passes
        SET
            pass_name = :pass_name,
            pass_type = :pass_type,
            validity_hours = :validity_hours,
            status = :status
        WHERE id = :gate_pass_id
    """

    return update_record(
        query,
        {
            "gate_pass_id": gate_pass_id,
            "pass_name": pass_name.strip(),
            "pass_type": pass_type,
            "validity_hours": int(validity_hours),
            "status": status
        }
    )


# TASK 10: Check whether gate pass has an active workflow

def gate_pass_has_active_workflow(gate_pass_id):

    query = """
        SELECT id
        FROM gate_pass_requests
        WHERE gate_pass_id = :gate_pass_id
        AND status != 'Rejected'
        LIMIT 1
    """

    result = fetch_one(
        query,
        {"gate_pass_id": gate_pass_id}
    )

    return result is not None


# TASK 10: Delete gate pass record

def delete_gate_pass_record(gate_pass_id):

    # First delete rejected requests linked to this gate pass.
    # This is necessary because the database has a foreign key
    # connecting gate_pass_requests to gate_passes.

    rejected_query = """
        DELETE FROM gate_pass_requests
        WHERE gate_pass_id = :gate_pass_id
        AND status = 'Rejected'
    """

    delete_record(
        rejected_query,
        {"gate_pass_id": gate_pass_id}
    )

    # Then delete the gate pass itself.

    query = """
        DELETE FROM gate_passes
        WHERE id = :gate_pass_id
    """

    return delete_record(
        query,
        {"gate_pass_id": gate_pass_id}
    )