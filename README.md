# Python Full-Stack Internship Projects

## 📌 Overview

This repository contains my **6-month Python internship projects**, covering Python fundamentals, Flask web development, REST API development, database management, authentication, dashboards, and full-stack application development.

The projects were developed progressively to gain practical experience in Python programming, web development, REST APIs, databases, authentication, and real-world software development.

---

## 📂 Projects

### Month 1 — Python Fundamentals: Contact Book

A command-line Contact Book application developed using Python.

**Features:**

* Add contacts
* View contacts
* Search contacts
* Store contact information in a text file
* Command-line interface

**Technologies:**

* Python
* File Handling
* Functions
* Conditional Statements
* Loops

**Project Folder:**
`Month1_Python_Contact_Book/`

---

### Month 2 — Online Feedback Collector

A full-stack feedback collection web application with an administrator dashboard.

**Features:**

* Feedback submission form
* Name and email collection
* 1–5 rating system
* Comments
* SQLite database
* Admin login
* Feedback dashboard
* Average rating
* Rating distribution chart
* CSV export
* REST API endpoint

**Technologies:**

* Python
* Flask
* SQLite
* HTML
* CSS
* JavaScript
* Bootstrap
* Chart.js

**Project Folder:**
`Month2_Online_Feedback_Collector/`

---

### Month 3 — CRM Customer & Lead Management System

A CRM application designed to manage customers, leads, and sales interactions.

**Features:**

* User signup and login
* JWT authentication
* Customer CRUD operations
* Lead CRUD operations
* Lead status filtering
* Assigned-user filtering
* Interaction management
* Dashboard statistics
* Admin role
* REST API

**Technologies:**

* Python
* Flask
* SQLAlchemy
* SQLite
* JWT
* REST API
* HTML
* JavaScript

**Project Folder:**
`Month3_CRM_System/`

---

### Month 4/5 — Bookstore Management REST API

A RESTful backend system for managing books, users, inventory, and orders.

**Features:**

* User registration
* JWT authentication
* Customer/Admin roles
* Book CRUD operations
* Book search
* Pagination
* Order management
* Order status management
* Inventory management
* Swagger/OpenAPI documentation
* Postman API collection

**Technologies:**

* Python
* Django
* Django REST Framework
* SQLite/PostgreSQL support
* JWT
* Swagger/OpenAPI

**Project Folder:**
`Month4_Bookstore_REST_API/`

---

### Month 6 — Grocery Store Management REST API

A RESTful backend application for managing grocery products, customers, inventory, and orders.

**Features:**

* User registration and login
* JWT authentication
* Customer/Admin roles
* Grocery item CRUD
* Search and filtering
* Pagination
* Order management
* Inventory tracking
* Order status updates
* Swagger API documentation
* Postman collection

**Technologies:**

* Python
* Django
* Django REST Framework
* SQLite
* JWT
* Swagger/OpenAPI

**Project Folder:**
`Month6_Grocery_REST_API/`

---

## 🛠️ Technologies Used

| Category             | Technologies                          |
| -------------------- | ------------------------------------- |
| Programming Language | Python                                |
| Frontend             | HTML, CSS, JavaScript, Bootstrap      |
| Backend              | Flask, Django                         |
| REST API             | Django REST Framework, Flask REST API |
| Database             | SQLite, PostgreSQL Support            |
| Authentication       | JWT                                   |
| ORM                  | SQLAlchemy, Django ORM                |
| API Documentation    | Swagger / OpenAPI                     |
| API Testing          | Postman                               |
| Data Visualization   | Chart.js                              |
| Version Control      | Git & GitHub                          |

---

## 📁 Repository Structure

```text
Python-Full-Stack-Internship/
│
├── Month1_Python_Contact_Book/
│   ├── contact_book.py
│   ├── contacts.txt
│   └── README.md
│
├── Month2_Online_Feedback_Collector/
│   ├── app.py
│   ├── database.db
│   ├── requirements.txt
│   ├── static/
│   ├── templates/
│   └── README.md
│
├── Month3_CRM_System/
│   ├── backend/
│   ├── frontend/
│   ├── postman_collection.json
│   └── README.md
│
├── Month4_Bookstore_REST_API/
│   ├── bookstore/
│   ├── store/
│   ├── manage.py
│   ├── requirements.txt
│   ├── postman_collection.json
│   └── README.md
│
├── Month6_Grocery_REST_API/
│   ├── grocery/
│   ├── store/
│   ├── manage.py
│   ├── requirements.txt
│   ├── postman_collection.json
│   └── README.md
│
└── README.md
```

---

## 🚀 How to Run

### Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### Month 1

```bash
cd Month1_Python_Contact_Book
python contact_book.py
```

### Month 2

```bash
cd Month2_Online_Feedback_Collector
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

### Month 3

```bash
cd Month3_CRM_System/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

API:

```text
http://127.0.0.1:5001
```

### Month 4/5

```bash
cd Month4_Bookstore_REST_API
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Swagger:

```text
http://127.0.0.1:8000/api/docs/
```

### Month 6

```bash
cd Month6_Grocery_REST_API
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Swagger:

```text
http://127.0.0.1:8000/api/docs/
```

---

## 🔐 Authentication

The REST API projects use **JWT authentication** for protected endpoints.

After login, include the token in API requests:

```text
Authorization: Bearer YOUR_ACCESS_TOKEN
```

Admin-only operations include management of books/grocery items and order-status updates.

---

## 🧪 API Testing

Postman collections are included in the respective project folders.

You can use them to test:

* Registration
* Login
* JWT authentication
* CRUD operations
* Search
* Filtering
* Orders
* Status updates

Swagger documentation is also available for the Django REST API projects.

---

## 🎯 Learning Outcomes

Through these projects, I gained practical experience in:

* Python programming
* File handling
* Flask development
* Django development
* REST API development
* CRUD operations
* Database design
* SQL and ORM concepts
* JWT authentication
* Role-based authorization
* API testing
* Swagger/OpenAPI
* Search and pagination
* Inventory and order management
* Dashboard development
* Git and GitHub

---

## 👨‍💻 Author

**Kaushal Patil**

Aspiring Python Developer | Data Analyst | Data Science Enthusiast

**Skills:** Python • SQL • Flask • Django • REST API • MySQL • Power BI • Machine Learning • Git • GitHub

---

## 📌 Internship Project Portfolio

This repository demonstrates my practical development journey across multiple Python projects, progressing from basic Python programming to full-stack applications and secure REST API development.

⭐ If you find these projects useful, consider giving the repository a star.
