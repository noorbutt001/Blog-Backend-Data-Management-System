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