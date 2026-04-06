# Finance Data Processing Dashboard API

A backend assignment project built with Django and Django REST Framework.

## Features
- User registration and login
- JWT authentication
- Create, view, update, and delete financial records
- Filter, search, and ordering for records
- Financial summary endpoint (income, expense, balance)
- Swagger API documentation

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite
- drf-yasg (Swagger)

## Project Setup

1. Clone the repository
2. Create virtual environment
3. Install dependencies

pip install -r requirements.txt

4. Run migrations

python manage.py migrate

5. Start development server

python manage.py runserver

## API Endpoints

### Auth
- /api/register/
- /api/token/
- /api/token/refresh/

### Records
- /records/
- /records/<id>/
- /records/summary/

### API Docs
- /swagger/

## Notes
- Users can only access their own financial records.
- Authentication required for records endpoints.
