# Cloud Bus Pass Management System

A **Cloud-based Bus Pass Management System** built using **Flask, SQLAlchemy, PostgreSQL, and Render**.  
This project allows users to register, log in, apply for bus passes, and view their pass history, while an admin can approve or reject applications.

## 🚀 Features
- User Registration and Login
- Admin Login
- Apply for Bus Pass
- View Pass Status
- Admin Approval / Rejection of Pass Requests
- Route and Pass Type Management
- Database integration using PostgreSQL
- Cloud deployment using Render

## 🛠️ Tech Stack
- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, Jinja2 Templates
- **Database:** PostgreSQL / SQLite
- **ORM:** SQLAlchemy
- **Deployment:** Render
- **Version Control:** Git & GitHub

## 📂 Project Structure
```bash
CodeAlpha_CloudBusPassSystem/
│── app.py
│── config.py
│── models.py
│── init_db.py
│── requirements.txt
│── build.sh
│── runtime.txt
│── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── apply_pass.html
│   ├── my_passes.html
│   ├── admin_dashboard.html
│   └── manage_routes.html
