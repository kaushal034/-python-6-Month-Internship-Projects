# Month 3 - CRM Software: Customer & Lead Management System

Flask + SQLAlchemy + SQLite + JWT REST API with a lightweight frontend.

## Implemented
- Signup/login/logout flow using JWT
- Customer CRUD
- Lead CRUD
- Lead status and assigned-user filtering
- Interaction logging tied to leads
- Dashboard statistics and recent interactions
- Admin role protection
- Input validation and JSON errors
- Responsive starter frontend

## Run
```bash
cd backend
python -m venv venv
# activate venv
pip install -r requirements.txt
python app.py
```
API: `http://127.0.0.1:5001`
Frontend: open `frontend/index.html`.

Demo admin:
`admin@crm.local` / `admin123`

## Main endpoints
- POST `/api/auth/signup`
- POST `/api/auth/login`
- GET/POST `/api/customers`
- GET/PUT/DELETE `/api/customers/<id>`
- GET/POST `/api/leads`
- GET/PUT/DELETE `/api/leads/<id>`
- GET/POST `/api/interactions`
- GET `/api/dashboard`

The source brief calls for customer/lead management, interactions, dashboard stats, secure routes, validation and a frontend structure. This implementation covers those core requirements.
