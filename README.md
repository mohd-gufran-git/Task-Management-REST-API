# Task Management REST API (Django REST Framework)

A secure RESTful API built with Django and Django REST Framework (DRF) supporting Token Authentication, User Registration, and full CRUD operations for personal tasks.

## Features
- User Registration API (`POST /api/register/`)
- Token Login API (`POST /api/login/`)
- Task CRUD Endpoints (`GET`, `POST`, `PUT`, `PATCH`, `DELETE` on `/api/tasks/`)
- User-isolated tasks (users can only view and modify their own tasks)

## Setup Instructions
1. Create a virtual environment:
   `python -m venv venv`
2. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run migrations:
   `python manage.py makemigrations`
   `python manage.py migrate`
5. Start server:
   `python manage.py runserver`

## Testing with Postman
1. `POST http://127.0.0.1:8000/api/register/` with JSON `{"username": "gufran", "password": "password123"}` -> returns `token`.
2. Add Header: `Authorization: Token <your_token>`
3. `POST http://127.0.0.1:8000/api/tasks/` with JSON `{"title": "Prepare for Django Interview", "completed": false}`
4. `GET http://127.0.0.1:8000/api/tasks/` to list all tasks.
