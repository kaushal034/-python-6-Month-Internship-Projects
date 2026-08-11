# Month 4/5 - Bookstore Management System REST API

Django REST Framework project with JWT authentication, role-based book management, orders, inventory updates, search, pagination and Swagger/OpenAPI.

## Requirements covered
- Books CRUD: `/api/books`
- Register: `/api/register`
- JWT login: `/api/login`
- Orders: `/api/orders`
- Order status: `/api/orders/<id>/status`
- Search books with `?search=python`
- Pagination through DRF page pagination
- Meaningful 400/401/404 errors
- Swagger: `/api/docs/`
- PostgreSQL support through environment variables; SQLite is the default local demo database.
- Admin users are Django staff users.

## Run
```bash
python -m venv venv
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Swagger: `http://127.0.0.1:8000/api/docs/`

## Create a book
Authenticate as admin and POST to `/api/books`.
