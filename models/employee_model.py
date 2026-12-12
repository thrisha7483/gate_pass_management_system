from models.db_helpers import (
    fetch_all,
    fetch_one,
    insert_record
)


# =====================================
# TASK 11: EMPLOYEE DASHBOARD
# =====================================

def get_employee_dashboard_stats(user_id):

    query = """
        SELECT
            COUNT(*) AS total_requests,

            SUM(CASE
                WHEN status = 'Approved' THEN 1
                ELSE 0
            END) AS approved_requests,

            SUM(CASE
                WHEN status = 'Completed' THEN 1
                ELSE 0
            END) AS completed_requests,

            SUM(CASE
                WHEN status IN ('Pending', 'Under Review') THEN 1
                ELSE 0
            END) AS active_requests

        FROM gate_pass_requests
        WHERE user_id = :user_id
    """

    result = fetch_one(query, {"user_id": user_id})

    return {
        "total_requests": result["total_requests"] or 0,
        "approved_requests": result["approved_requests"] or 0,
        "completed_requests": result["completed_requests"] or 0,
        "active_requests": result["active_requests"] or 0
    }


def get_employee_current_gate_pass_requests(user_id, limit=10):

    limit = max(1, int(limit))

    query = f"""
        SELECT
            r.id,
            g.pass_name AS gate_pass_name,
            r.request_date,
            r.status

        FROM gate_pass_requests r

        JOIN gate_passes g
            ON r.gate_pass_id = g.id

        WHERE r.user_id = :user_id

        ORDER BY r.request_date DESC, r.id DESC

        LIMIT {limit}
    """

    rows = fetch_all(query, {"user_id": user_id})

    current_requests = []

    for row in rows:

        item = dict(row)

        item["request_id"] = f"REQ-{item['id']:03d}"

        item["request_date"] = (
            item["request_date"].strftime("%Y-%m-%d")
            if item["request_date"] else ""
        )

        item["status_label"] = item["status"]
        item["status_class"] = item["status"].lower().replace(" ", "-")

        current_requests.append(item)

    return current_requests


# =====================================
# TASK 12: BROWSE AVAILABLE GATE PASSES
# =====================================

def get_available_gate_passes(search="", type_filter="all"):

    query = """
        SELECT
            id,
            pass_name,
            pass_type,
            validity_hours,
            status

        FROM gate_passes

        WHERE status = 'Active'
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

    query += " ORDER BY id ASC"

    return fetch_all(query, params)


# =====================================
# TASK 12: GET GATE PASS BY ID
# =====================================

def get_available_gate_pass_by_id(gate_pass_id):

    query = """
        SELECT
            id,
            pass_name,
            pass_type,
            validity_hours,
            status

        FROM gate_passes

        WHERE id = :gate_pass_id
        AND status = 'Active'

        LIMIT 1
    """

    return fetch_one(
        query,
        {"gate_pass_id": gate_pass_id}
    )


# =====================================
# TASK 12: SUBMIT GATE PASS REQUEST
# =====================================

def submit_gate_pass_request(user_id, gate_pass_id, request_reason):

    query = """
        INSERT INTO gate_pass_requests
        (
            user_id,
            gate_pass_id,
            request_date,
            status,
            request_reason
        )

        VALUES
        (
            :user_id,
            :gate_pass_id,
            CURRENT_DATE,
            'Pending',
            :request_reason
        )
    """

    return insert_record(
        query,
        {
            "user_id": user_id,
            "gate_pass_id": gate_pass_id,
            "request_reason": request_reason.strip()
        }
    )


# =====================================
# TASK 12: GET EMPLOYEE REQUESTS
# =====================================

def get_employee_requests(user_id):

    query = """
        SELECT
            r.id,
            r.gate_pass_id,
            g.pass_name AS gate_pass_name,
            g.pass_type,
            r.request_date,
            r.request_reason,
            r.status

        FROM gate_pass_requests r

        JOIN gate_passes g
            ON r.gate_pass_id = g.id

        WHERE r.user_id = :user_id

        ORDER BY r.request_date DESC, r.id DESC
    """

    rows = fetch_all(query, {"user_id": user_id})

    requests = []

    for row in rows:

        item = dict(row)

        item["request_id"] = f"REQ-{item['id']:03d}"

        item["request_date"] = (
            item["request_date"].strftime("%Y-%m-%d")
            if item["request_date"] else ""
        )

        item["status_label"] = item["status"]
        item["status_class"] = item["status"].lower().replace(" ", "-")

        requests.append(item)

    return requests


# =====================================
# TASK 18: EMPLOYEE REQUEST HISTORY
# =====================================

def get_employee_request_history(
    user_id,
    search="",
    status_filter="all"
):

    query = """
        SELECT
            r.id,
            r.gate_pass_id,
            g.pass_name AS gate_pass_name,
            g.pass_type,
            r.request_date,
            r.request_reason,
            r.status

        FROM gate_pass_requests r

        JOIN gate_passes g
            ON r.gate_pass_id = g.id

        WHERE r.user_id = :user_id

        AND r.status IN ('Approved', 'Rejected', 'Completed')
    """

    params = {"user_id": user_id}

    if search:

        query += """
            AND (
                LOWER(g.pass_name) LIKE LOWER(:search)
                OR LOWER(g.pass_type) LIKE LOWER(:search)
                OR LOWER(r.request_reason) LIKE LOWER(:search)
            )
        """

        params["search"] = f"%{search.strip()}%"

    allowed_statuses = ["Approved", "Rejected", "Completed"]

    if status_filter in allowed_statuses:

        query += " AND r.status = :status_filter"

        params["status_filter"] = status_filter

    query += """
        ORDER BY r.request_date DESC, r.id DESC
    """

    rows = fetch_all(query, params)

    history = []

    for row in rows:

        item = dict(row)

        item["request_id"] = f"REQ-{item['id']:03d}"

        item["request_date"] = (
            item["request_date"].strftime("%Y-%m-%d")
            if item["request_date"] else ""
        )

        item["status_label"] = item["status"]
        item["status_class"] = (
            item["status"].lower().replace(" ", "-")
        )

        history.append(item)

    return history