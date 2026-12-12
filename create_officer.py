from app import app
from models.user_model import create_security_officer

with app.app_context():
    create_security_officer(
        name="Test Officer",
        email="officer@gatepass.com",
        password="officer123",
        employee_id="OFF001"
    )

print("Security Officer account created.")