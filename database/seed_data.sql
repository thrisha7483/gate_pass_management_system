USE gate_pass_management_db;

INSERT INTO users
(name, email, password, role, employee_id)
VALUES
(
    'Admin User',
    'admin@example.com',
    'admin123',
    'security_officer',
    'SEC001'
),
(
    'Demo Employee',
    'end_user@example.com',
    'user123',
    'employee',
    'EMP001'
)
ON DUPLICATE KEY UPDATE
email = VALUES(email);