# Secure Login System Web Application

A professional cybersecurity-focused authentication system built using Python, Flask, SQLite, Bootstrap, and secure authentication practices.

This project demonstrates secure user authentication workflows including password hashing, session management, CSRF protection, SQL injection prevention, and optional Two-Factor Authentication (2FA).

---

# Features

## Authentication Features

- Secure User Registration
- Secure User Login
- Password Hashing using bcrypt
- Session-Based Authentication
- Secure Logout
- Protected Dashboard
- Optional Two-Factor Authentication (2FA)

---

## Security Features

- SQL Injection Prevention
- Password Strength Validation
- Secure Session Management
- CSRF Protection Ready
- Secure Password Storage
- Input Validation & Sanitization
- Flask-Login Authentication
- Secure Cookies
- Session Timeout Support

---

## UI Features

- Responsive Bootstrap 5 UI
- Professional Login/Register Pages
- Dashboard Interface
- Flash Message Alerts
- Clean Modern Design

---

# Technologies Used

## Backend

- Python
- Flask
- Flask-Login
- Flask-WTF
- SQLAlchemy
- bcrypt

---

## Frontend

- HTML5
- CSS3
- Bootstrap 5

---

## Database

- SQLite

---

# Project Structure

```text
secure_login_system/
│
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── setup_2fa.html
│   ├── verify_2fa.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── images/
│
├── models/
│   └── user_model.py
│
├── routes/
│   └── auth_routes.py
│
├── utils/
│   ├── database.py
│   ├── security.py
│   └── validators.py
│
└── instance/
```

---

# Installation Guide

## Step 1 — Clone Repository

```bash
git clone https://github.com/your-username/secure_login_system.git
```

---

## Step 2 — Navigate to Project Folder

```bash
cd secure_login_system
```

---

## Step 3 — Create Virtual Environment

### Windows

```bash
python -m venv venv
```

### Linux / Mac

```bash
python3 -m venv venv
```

---

## Step 4 — Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Step 5 — Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Start the Flask server:

```bash
python app.py
```

---

# Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

---

# Default Workflow

## Register

- Create a new account
- Enter username, email, and password
- Password is securely hashed before storage

---

## Login

- Enter credentials
- Password is verified securely using bcrypt
- Session is created after successful login

---

## Dashboard

Authenticated users can:

- View profile information
- Access protected pages
- Enable Two-Factor Authentication

---

## Logout

- Session is securely cleared
- User is redirected to login page

---

# Two-Factor Authentication (2FA)

This project supports optional 2FA using:

- Google Authenticator
- Microsoft Authenticator

### Setup Process

1. Login to account
2. Open Dashboard
3. Click "Setup 2FA"
4. Scan QR code using authenticator app
5. Verify OTP
6. 2FA becomes enabled

---

# Security Measures Implemented

| Security Feature | Implemented |
|---|---|
| Password Hashing | ✅ |
| SQL Injection Prevention | ✅ |
| Secure Sessions | ✅ |
| Input Validation | ✅ |
| Session Management | ✅ |
| Authentication Protection | ✅ |
| 2FA Support | ✅ |
| Secure Logout | ✅ |
| Prepared SQL Queries | ✅ |

---

# Important Notes

## Do NOT Upload These Files to GitHub

```text
venv/
__pycache__/
*.pyc
instance/
```

Use `.gitignore` to exclude them.

---

# Example .gitignore

```gitignore
venv/
__pycache__/
*.pyc
instance/
.env
```

---

# Future Improvements

Possible enhancements:

- Email Verification
- Password Reset via Email
- CAPTCHA Protection
- JWT Authentication
- Role-Based Access Control
- Login Rate Limiting
- HTTPS Deployment
- Docker Support
- Admin Dashboard
- Audit Logging

---

# Learning Outcomes

This project demonstrates:

- Authentication System Design
- Secure Password Handling
- Flask Web Development
- Session Security
- Cybersecurity Best Practices
- Defensive Programming
- Web Application Security

---

# Suitable For

- Cybersecurity Internship Projects
- Resume Projects
- Portfolio Showcase
- Academic Mini Projects
- Flask Authentication Learning

---

# PINNINTI DEEKSHITH REDDY

Developed as a professional cybersecurity-focused Flask authentication project.
