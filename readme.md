# User Management System

A simple and interactive User Management System built using Python, Streamlit, and MySQL.  
This project allows users to register, log in, update account details, and delete accounts with proper validation.

---

## Features

- User Signup
- User Login Authentication
- Strong Password Validation
- Update User Account
- Delete User Account
- MySQL Database Integration
- Interactive Streamlit User Interface

---

## Technologies Used

- Python
- Streamlit
- MySQL
- mysql-connector-python

---

## Project Structure

```bash
user_project/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/anjum-tech7070/User-management-system-streamlit.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create MySQL Database

```sql
CREATE DATABASE user_management;

USE user_management;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE,
    password VARCHAR(100)
);
```

### 4. Run Streamlit App

```bash
streamlit run app.py
```

---

## Functionalities

### Signup
- Create new user account
- Username validation
- Strong password validation

### Login
- User authentication
- Incorrect password handling

### Update Account
- Update username and password

### Delete Account
- Delete user account permanently

---

## Password Validation Rules

Password must contain:
- Minimum 8 characters
- One uppercase letter
- One lowercase letter
- One number
- One special character

Example:

```text
Admin@123
```

---

