
# Gate Pass Management System

## 1. Project Overview

The Gate Pass Management System is a web-based application developed using Python Flask and MySQL. It helps manage employee gate pass requests digitally.

Employees can apply for gate passes, track their request status, and view their request history. Security officers can review requests and approve or reject them. Administrators can manage users.

## 2. Project Objectives

- To simplify the gate pass application process.
- To reduce manual paperwork.
- To provide a centralized system for managing gate pass requests.
- To make request approval and tracking easier.
- To maintain gate pass records in a database.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MySQL | Database management |
| Flask-SQLAlchemy | Database interaction |
| PyMySQL | MySQL connectivity |
| HTML | Web page structure |
| CSS | Web page styling |
| JavaScript | Client-side functionality |
| Bootstrap (if used) | Responsive user interface |

## 4. User Modules

### 4.1 Admin
- Login to the admin dashboard.
- Manage system users.
- View and manage user details.
- Monitor the application.

### 4.2 Employee
- Register and log in.
- Access the employee dashboard.
- Apply for a gate pass.
- View submitted gate pass requests.
- Check request status.
- View request history.

### 4.3 Security Officer
- Log in to the security officer dashboard.
- View employee gate pass requests.
- View request details.
- Approve or reject requests.
- Manage gate pass requests.

## 5. Main Features

- User authentication and login.
- Role-based dashboards.
- Employee gate pass application.
- Gate pass request management.
- Request approval and rejection.
- Request status tracking.
- Request history.
- Admin user management.
- MySQL database integration.

## 6. Project Folder Structure

```text
Gate-Pass-Management-System/
│
├── app.py
├── create_officer.py
├── requirements.txt
├── database.sql
├── README.md
│
├── controllers/
│
├── models/
│
├── database/
│
├── templates/
│
└── static/
    ├── css/
    ├── js/
    └── images/
```

## 7. Software Requirements

- Windows 10 or later
- Python 3
- MySQL Server
- MySQL Workbench
- Visual Studio Code
- Web browser

## 8. Installation and Execution

### Step 1: Install Python Packages

Open the terminal in the project folder and execute:

```bash
pip install -r requirements.txt
```

### Step 2: Set Up the Database

1. Open MySQL Workbench.
2. Create the database using the database name configured in the application.
3. Import or execute the `database.sql` file.
4. Verify that the required tables are created.

### Step 3: Configure Database Connection

Configure the MySQL database name, username, password, host, and other required settings according to the database connection code in the project.

Do not share database passwords or secret configuration values publicly.

### Step 4: Run the Application

Open the VS Code terminal and execute:

```bash
python app.py
```

### Step 5: Open the Application

Open a web browser and enter the local URL displayed in the terminal, usually:

```text
http://127.0.0.1:5000/
```

## 9. Database

Database Management System: MySQL

Database export file: `database.sql`

The database stores user details and gate pass request information.

## 10. Expected Outcome

The system provides a simple and organized way to apply for, review, approve, reject, and track employee gate pass requests through a web application.

## 11. Conclusion

The Gate Pass Management System reduces manual work and makes the gate pass process more efficient. It provides separate interfaces for administrators, employees, and security officers, helping manage gate pass requests in a centralized manner.
