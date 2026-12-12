from models.db_helpers import fetch_one, insert_record
def find_user_by_email_or_employee_id(email, employee_id):
    query = """
        SELECT *
        FROM users
        WHERE email = :email
           OR employee_id = :employee_id
        LIMIT 1
    """
    return fetch_one(
        query,
        {
            "email": email,
            "employee_id": employee_id
        }
    )
def create_user(name, email, password, employee_id):

    query = """
        INSERT INTO users
        (name, email, password, role, employee_id)
        VALUES
        (:name, :email, :password, 'employee', :employee_id)
    """
    return insert_record(
        query,
        {
            "name": name,
            "email": email,
            "password": password,
            "employee_id": employee_id
        }
    )
def validate_login(email, password):
    query = """
        SELECT *
        FROM users
        WHERE email = :email
        AND password = :password
        LIMIT 1
    """

    return fetch_one(
        query,
        {
            "email": email,
            "password": password
        }
    )

def create_security_officer(name, email, password, employee_id):
    query = """
        INSERT INTO users (name, email, password, role, employee_id)
        VALUES (:name, :email, :password, 'security_officer', :employee_id)
    """

    return insert_record(
        query,
        {
            "name": name,
            "email": email,
            "password": password,
            "employee_id": employee_id
        }
    )


def authenticate_user(email, password):
    user = validate_login(email, password)

    if user is None:
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"],
        "role": user["role"]
    }