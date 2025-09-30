# 📚 Learning Management System API

A  RESTful API for an online learning platform. Instructors create courses, students enroll and learn.

## Features

- JWT Authentication (Admin, Instructor, Student roles)
- Course & Lesson Management
- Student Enrollment & Progress Tracking
- Course Reviews & Ratings
- Search & Filter Courses

## Tech Stack

- Django REST Framework
- JWT Authentication
- PostgreSQL

## 📁 Project Structure

```
lms_project/
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── lms_project/
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   ├── production.py
│   │   └── testing.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── accounts/        # User management & authentication
│   ├── courses/         # Course management
│   ├── lessons/         # Lessons & materials
│   ├── enrollments/     # Student enrollments & progress
│   ├── reviews/         # Course reviews & ratings
|   ├── progress/        # student progress
│   └── common/          # Shared utilities
├── media/               # User uploads (videos, PDFs)
├── static/
└── tests/
```

## Quick Start

1. **Clone & Install**
   ```bash
   git clone https://github.com/MayarQasrawi/Django-Auth-App.git
   cd Django-Auth-App
   pip install -r requirements.txt
   ```

2. **Setup**
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

3. **Access API**
   ```
   http://localhost:8000/api/
   ```
