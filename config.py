"""Application configuration settings."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database
DATABASE_NAME = os.path.join(BASE_DIR, "blog.db")

# Pagination
POSTS_PER_PAGE = 5

# PDF Export
EXPORT_DIR = os.path.join(BASE_DIR, "exports")

# Security
HASH_ITERATIONS = 100_000
SALT_BYTES = 16