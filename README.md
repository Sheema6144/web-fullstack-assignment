# Web Fullstack Assignment

Let’s dive in 👋  

This project is a **full-stack web application** developed using **Django**, implementing both backend and frontend functionality with database integration.

---

## 📌 Features

- Backend developed using Django
- Admin panel using Django Admin
- Dynamic landing page using Django Templates
- Sections included:
  - Our Projects
  - Happy Clients
  - Contact Form
  - Newsletter Subscription
- Contact form and newsletter data stored in database
- CRUD operations handled via admin panel

---

## 🛠️ Tech Stack

- Backend: Django (Python)
- Frontend: HTML, Bootstrap
- Database: SQLite
- Version Control: GitHub

---

## ▶️ How to Run the Project Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install django pillow
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
> Note: The application runs locally using Django’s development server.
