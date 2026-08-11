# Month 2 - Online Feedback Collector with Admin Dashboard

Full-stack Flask + SQLite feedback application.

## Features
- Feedback form: name, email, rating 1-5, comments
- POST `/submit-feedback`
- SQLite `Feedback` table
- Admin dashboard with total count, average rating, chart and all entries
- CSV export
- Admin login
- `/api/feedback` REST endpoint
- Bootstrap UI

## Run
`pip install -r requirements.txt`
`python app.py`
Open `http://127.0.0.1:5000/`.

Admin demo: `admin` / `admin123`.
