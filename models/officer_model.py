from models.db_helpers import (
    fetch_one,
    fetch_all,
    update_record
)


# =====================================
# TASK 11: OFFICER DASHBOARD STATISTICS
# =====================================

def get_officer_dashboard_stats():

    total_result = fetch_one("""
        SELECT COUNT(*) AS total
        FROM gate_passes
    """)

    available_result = fetch_one("""
        SELECT COUNT(*) AS total
        FROM gate_passes
        WHERE LOWER(TRIM(status)) = 'active'
    """)

    pending_result = fetch_one("""
        SELECT COUNT(*) AS total
        FROM gate_pass_requests
        WHERE LOWER(TRIM(status)) = 'pending'
    """)

    active_result = fetch_one("""
        SELECT COUNT(*) AS total
        FROM gate_pass_requests
        WHERE LOWER(TRIM(status)) = 'active'
    """)

    return {
        "total_gate_passes": total_result["total"],
        "available_gate_passes": available_result["total"],
        "pending_requests": pending_result["total"],
        "active_requests": active_result["total"]
    }


# =====================================
# TASK 11: RECENT GATE PASS REQUESTS
# =====================================

def get_recent_gate_pass_requests(limit=5):

    try:
        limit = int(limit)
    except (TypeError, ValueError):
        limit = 5

    if limit < 1:
        limit = 5

    query = f"""
        SELECT
            gpr.id AS request_id,
            gp.pass_name AS gate_pass_name,
            u.name AS employee_name,
            gpr.request_date,
            gpr.status,
            LOWER(REPLACE(TRIM(gpr.status), ' ', '-')) AS status_class

        FROM gate_pass_requests AS gpr

        JOIN gate_passes AS gp
            ON gpr.gate_pass_id = gp.id

        JOIN users AS u
            ON gpr.user_id = u.id

        ORDER BY
            gpr.request_date DESC,
            gpr.id DESC

        LIMIT {limit}
    """

    return fetch_all(query)


# =====================================
# TASK 13: GET ALL EMPLOYEE REQUESTS
# =====================================

def get_all_gate_pass_requests(
    search="",
    status_filter="all"
):

    query = """
        SELECT
            gpr.id AS request_id,
            gpr.user_id,
            gpr.gate_pass_id,
            u.name AS employee_name,
            gp.pass_name AS gate_pass_name,
            gp.pass_type,
            gp.validity_hours,
            gpr.request_date,
            gpr.request_reason,
            gpr.status

        FROM gate_pass_requests AS gpr

        JOIN gate_passes AS gp
            ON gpr.gate_pass_id = gp.id

        JOIN users AS u
            ON gpr.user_id = u.id

        WHERE 1=1
    """

    params = {}

    if search:

        query += """
            AND (
                LOWER(u.name) LIKE LOWER(:search)
                OR LOWER(gp.pass_name) LIKE LOWER(:search)
            )
        """

        params["search"] = f"%{search.strip()}%"

    if status_filter != "all":

        query += """
            AND gpr.status = :status_filter
        """

        params["status_filter"] = status_filter

    query += """
        ORDER BY
            gpr.request_date DESC,
            gpr.id DESC
    """

    return fetch_all(query, params)


# =====================================
# TASK 13: GET REQUEST BY ID
# =====================================

def get_gate_pass_request_by_id(request_id):

    query = """
        SELECT
            gpr.id AS request_id,
            gpr.user_id,
            gpr.gate_pass_id,
            u.name AS employee_name,
            gp.pass_name AS gate_pass_name,
            gp.pass_type,
            gp.validity_hours,
            gpr.request_date,
            gpr.request_reason,
            gpr.status

        FROM gate_pass_requests AS gpr

        JOIN gate_passes AS gp
            ON gpr.gate_pass_id = gp.id

        JOIN users AS u
            ON gpr.user_id = u.id

        WHERE gpr.id = :request_id

        LIMIT 1
    """

    return fetch_one(
        query,
        {"request_id": request_id}
    )


# =====================================
# TASK 13: APPROVE OR REJECT REQUEST
# =====================================

def update_gate_pass_request_status(
    request_id,
    new_status
):

    if new_status not in ["Approved", "Rejected"]:
        return 0

    query = """
        UPDATE gate_pass_requests

        SET status = :new_status

        WHERE id = :request_id
        AND status IN ('Pending', 'Under Review')
    """

    return update_record(
        query,
        {
            "request_id": request_id,
            "new_status": new_status
        }
    )


# =====================================
# TASK 19: GET APPROVED REQUESTS
# =====================================

def get_approved_gate_pass_requests():

    query = """
        SELECT
            gpr.id AS request_id,
            gpr.user_id,
            gpr.gate_pass_id,
            u.name AS employee_name,
            gp.pass_name AS gate_pass_name,
            gp.pass_type,
            gp.validity_hours,
            gpr.request_date,
            gpr.request_reason,
            gpr.status

        FROM gate_pass_requests AS gpr

        JOIN gate_passes AS gp
            ON gpr.gate_pass_id = gp.id

        JOIN users AS u
            ON gpr.user_id = u.id

        WHERE gpr.status = 'Approved'

        ORDER BY gpr.request_date ASC, gpr.id ASC
    """

    return fetch_all(query)


# =====================================
# TASK 19: COMPLETE GATE PASS REQUEST
# =====================================

def complete_gate_pass_request(request_id):

    query = """
        UPDATE gate_pass_requests

        SET status = 'Completed'

        WHERE id = :request_id
        AND status = 'Approved'
    """

    return update_record(
        query,
        {"request_id": request_id}
    )


# =====================================
# TASK 21: OFFICER REQUEST HISTORY
# =====================================

def get_officer_request_history(search="", status_filter="all"):

    query = """
        SELECT
            gpr.id AS request_id,
            u.name AS employee_name,
            gp.pass_name AS gate_pass_name,
            gp.pass_type,
            gpr.request_date,
            gpr.request_reason,
            gpr.status

        FROM gate_pass_requests AS gpr

        JOIN gate_passes AS gp
            ON gpr.gate_pass_id = gp.id

        JOIN users AS u
            ON gpr.user_id = u.id

        WHERE gpr.status IN (
            'Approved',
            'Rejected',
            'Completed'
        )
    """

    params = {}

    if search:
        query += """
            AND (
                LOWER(u.name) LIKE LOWER(:search)
                OR LOWER(gp.pass_name) LIKE LOWER(:search)
                OR LOWER(gp.pass_type) LIKE LOWER(:search)
            )
        """
        params["search"] = f"%{search.strip()}%"

    allowed_statuses = ["Approved", "Rejected", "Completed"]

    if status_filter in allowed_statuses:
        query += " AND gpr.status = :status_filter"
        params["status_filter"] = status_filter

    query += """
        ORDER BY gpr.request_date DESC, gpr.id DESC
    """

    rows = fetch_all(query, params)

    history = []

    for row in rows:
        item = dict(row)

        item["request_id_label"] = f"REQ-{item['request_id']:03d}"

        item["request_date"] = (
            item["request_date"].strftime("%Y-%m-%d")
            if item["request_date"] else ""
        )

        item["status_class"] = (
            item["status"].lower().replace(" ", "-")
        )

        history.append(item)

    return history