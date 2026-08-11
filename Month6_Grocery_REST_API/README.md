# Month 6 - Grocery Store Management System REST API

Django REST Framework API implementing grocery item CRUD, JWT authentication, role-based access, ordering, inventory deduction, search/filtering, pagination and Swagger documentation.

## Run
`python -m venv venv`
`pip install -r requirements.txt`
`python manage.py makemigrations`
`python manage.py migrate`
`python manage.py createsuperuser`
`python manage.py runserver`

Swagger: `/api/docs/`

## Main endpoints
- POST `/api/register`
- POST `/api/login`
- GET `/api/items`
- POST/PUT/DELETE `/api/items` (admin)
- GET/POST `/api/orders`
- GET `/api/orders/<id>`
- PUT `/api/orders/<id>/status` (admin)
- Search: `/api/items?search=milk`
- Filter: `/api/items?category=Dairy&brand=Amul`

SQLite is used for a simple local demo; the project can be configured for PostgreSQL/MySQL by changing Django database settings.
