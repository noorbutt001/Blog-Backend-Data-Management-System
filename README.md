blog_backend/
│
├── main.py                 # Entry point & menu system
├── database.py             # Database connection & schema
├── config.py               # Configuration settings
│
├── models/
│   ├── __init__.py
│   ├── user.py             # User model & operations
│   ├── post.py             # Post model & operations
│   └── comment.py          # Comment model & operations
│
├── services/
│   ├── __init__.py
│   ├── auth_service.py     # Authentication & password hashing
│   ├── post_service.py     # Post business logic
│   ├── comment_service.py  # Comment business logic
│   └── pdf_service.py      # Export to PDF
│
├── utils/
│   ├── __init__.py
│   ├── validators.py       # Input validation
│   └── helpers.py          # Helper functions
│
└── requirements.txt
# Blog Backend Data Management System

## Overview

The Blog Backend Data Management System is a modular Python application that provides complete blog management functionality using SQLite. The system supports user authentication, post management, comments, search functionality, category filtering, likes/dislikes, PDF export, and administrative controls.

This project demonstrates Object-Oriented Programming (OOP), database management, modular software design, secure password hashing, and CRUD operations.

---

## Features

### User Management

* User Registration
* User Login and Logout
* Secure Password Hashing (PBKDF2 + Salt)
* User Profile Management
* Admin and Regular User Roles

### Blog Post Management

* Create Posts
* View Posts
* View Single Post Details
* Edit Posts
* Delete Posts
* Author Tracking

### Comment System

* Add Comments
* View Comments
* Post-wise Comment Management

### Search and Filtering

* Search Posts by Keyword
* Filter Posts by Category
* Pagination Support

### Engagement Features

* Like Posts
* Dislike Posts

### Administration

* Admin Dashboard
* User Statistics
* Post Statistics

### Export Features

* Export Posts to PDF
* Automatic Text File Fallback if PDF Library Is Missing

---

## Project Structure

```text
blog_backend/
│
├── main.py
├── database.py
├── config.py
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── post.py
│   └── comment.py
│
├── services/
│   ├── __init__.py
│   ├── auth_service.py
│   ├── post_service.py
│   ├── comment_service.py
│   └── pdf_service.py
│
├── utils/
│   ├── __init__.py
│   ├── validators.py
│   └── helpers.py
│
├── exports/
├── blog.db
├── requirements.txt
└── README.md
```

---

## Technologies Used

* Python 3.x
* SQLite Database
* Object-Oriented Programming (OOP)
* PBKDF2 Password Hashing
* FPDF2 Library
* Modular Software Architecture

---

## Installation

### Clone or Download the Project

```bash
git clone <repository-url>
cd blog_backend
```

### Create Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate Virtual Environment:

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Execute the following command:

```bash
python main.py
```

The SQLite database will be created automatically during the first run.

---

## Default Workflow

### Step 1: Register

Select:

```text
11. Register
```

Provide:

* Username
* Email
* Password

### Step 2: Login

Select:

```text
12. Login
```

Enter username and password.

### Step 3: Create a Post

Select:

```text
1. Create Post
```

Enter:

* Title
* Content
* Category
* Tags

### Step 4: Manage Posts

Use:

```text
2. View Posts
3. View Single Post
4. Edit Post
5. Delete Post
```

### Step 5: Interact with Posts

Use:

```text
6. Add Comment
10. Like/Dislike Post
```

### Step 6: Search and Filter

Use:

```text
8. Search Posts
9. Filter by Category
```

### Step 7: Export

Use:

```text
15. Export Post to PDF
```

---

## Database Schema

### Users Table

| Column        | Type    |
| ------------- | ------- |
| id            | INTEGER |
| username      | TEXT    |
| email         | TEXT    |
| password_hash | TEXT    |
| salt          | TEXT    |
| is_admin      | INTEGER |
| created_at    | TEXT    |

### Posts Table

| Column     | Type    |
| ---------- | ------- |
| id         | INTEGER |
| title      | TEXT    |
| content    | TEXT    |
| author_id  | INTEGER |
| category   | TEXT    |
| tags       | TEXT    |
| likes      | INTEGER |
| dislikes   | INTEGER |
| created_at | TEXT    |
| updated_at | TEXT    |

### Comments Table

| Column     | Type    |
| ---------- | ------- |
| id         | INTEGER |
| post_id    | INTEGER |
| commenter  | TEXT    |
| message    | TEXT    |
| created_at | TEXT    |

---

## Security Features

* PBKDF2-HMAC-SHA256 Password Hashing
* Random Salt Generation
* Parameterized SQL Queries
* Input Validation
* Exception Handling
* Database Transaction Rollback Support

---

## Requirements

```text
Python 3.9+
fpdf2>=2.7.0
```

Install:

```bash
pip install fpdf2
```

---

## Future Improvements

* Flask REST API Version
* Django Integration
* JWT Authentication
* User Profile Pictures
* Email Verification
* Password Reset System
* Rich Text Editor
* Post Drafts
* Analytics Dashboard
* Unit Testing with PyTest

---

## Learning Outcomes

This project demonstrates:

* Object-Oriented Programming
* Database Management with SQLite
* Authentication and Authorization
* Secure Password Storage
* CRUD Operations
* Modular Programming
* File Export Functionality
* Error Handling and Validation

---

## Author

Developed as a Python Database Management and Software Engineering Project.

## License

This project is intended for educational and academic purposes.
