CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL DEFAULT 'employee',
    employee_id VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS gate_passes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    pass_name VARCHAR(100) NOT NULL,
    pass_type VARCHAR(50) NOT NULL,
    validity_hours INT NOT NULL,
    status VARCHAR(30) NOT NULL
);

CREATE TABLE IF NOT EXISTS gate_pass_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    gate_pass_id INT NOT NULL,
    request_date DATE NOT NULL,
    status VARCHAR(30) NOT NULL,

    FOREIGN KEY (user_id)
        REFERENCES users(id),

    FOREIGN KEY (gate_pass_id)
        REFERENCES gate_passes(id)
);

CREATE TABLE IF NOT EXISTS gate_pass_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    gate_pass_id INT NOT NULL,
    processed_date DATE,
    status VARCHAR(30) NOT NULL,

    FOREIGN KEY (user_id)
        REFERENCES users(id),

    FOREIGN KEY (gate_pass_id)
        REFERENCES gate_passes(id)
);