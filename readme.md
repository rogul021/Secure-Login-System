# Secure Login System

A simple and secure web-based login system built using **Python, Flask, SQLite, and bcrypt**. This project demonstrates secure user authentication practices such as password hashing, session management, input validation, and protection against SQL injection attacks.

## Features

- User Registration
- User Login
- Secure Password Hashing using bcrypt
- SQLite Database Integration
- Session Management
- Logout Functionality
- Input Validation
- Protection Against SQL Injection using Parameterized Queries

## Technologies Used

- Python
- Flask
- SQLite
- bcrypt

## Project Structure

```text
secure-login-system/
│
├── app.py
├── users.db
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/secure-login-system.git
cd secure-login-system
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Requirements

Create a `requirements.txt` file:

```text
Flask
bcrypt
```

### 4. Run the Application

```bash
python app.py
```

The application will start on:

```text
http://127.0.0.1:5000
```

## How It Works

### Registration

- Users create an account with a username and password.
- Passwords are hashed using bcrypt before being stored in the database.
- Plain-text passwords are never saved.

### Login

- Users enter their credentials.
- The entered password is verified against the stored bcrypt hash.
- A session is created after successful authentication.

### Logout

- User session is destroyed.
- Access to protected content is removed.

## Security Features

### Password Hashing

Passwords are securely hashed using bcrypt:

```python
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
```

### SQL Injection Prevention

Parameterized queries are used to prevent SQL injection attacks:

```python
cursor.execute(
    "SELECT password FROM users WHERE username=?",
    (username,)
)
```

### Session Management

Flask sessions are used to maintain authenticated user states:

```python
session["user"] = username
```

## Example Workflow

1. Register a new account.
2. Login using the registered credentials.
3. Access the protected home page.
4. Logout securely.

## Learning Outcomes

This project helped me understand:

- Web Authentication
- Password Hashing
- Secure User Management
- Session Handling
- SQL Injection Prevention
- Flask Web Development
- Database Integration with SQLite

## Future Improvements

- Two-Factor Authentication (2FA)
- Password Reset Functionality
- Email Verification
- Account Lockout after Failed Login Attempts
- Strong Password Policy Enforcement
- CSRF Protection
- Login Activity Monitoring

## Author

Developed as a cybersecurity and secure web development learning project.