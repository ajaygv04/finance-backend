# Finance Backend API

## Overview

This project is a backend system for managing financial data with role-based access control.
It allows users to manage financial records and view summarized insights.

---

## Features

* User management (Admin, Analyst, Viewer)
* Financial records (income & expense)
* Filtering records by type and category
* Dashboard summary:

  * Total income
  * Total expenses
  * Net balance
  * Category-wise totals
  * Monthly trends
* Role-based access control
* Input validation

---

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite

---

## Setup Instructions

1. Create virtual environment:

```
python -m venv venv
```

2. Activate:

```
source venv/Scripts/activate
```

3. Install dependencies:

```
pip install fastapi uvicorn sqlalchemy pydantic python-multipart
```

4. Run server:

```
uvicorn app.main:app --reload
```

---

## API Documentation

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## Roles

* Admin → full access
* Analyst → read + summary
* Viewer → limited access

---

## Example Workflow

1. Create user
2. Add financial records
3. View summary dashboard

---

## Notes

* Uses SQLite for simplicity
* Role is passed via request header
* Designed for clarity and maintainability

---

## Author

Backend developed as part of assessment project.
