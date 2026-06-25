"""Reusable input validation functions."""
import re


class ValidationError(Exception):
    """Raised when user input fails validation."""
    pass


def validate_non_empty(value: str, field_name: str) -> str:
    """Ensure a string is not empty/whitespace."""
    if value is None or not value.strip():
        raise ValidationError(f"{field_name} cannot be empty.")
    return value.strip()


def validate_username(username: str) -> str:
    username = validate_non_empty(username, "Username")
    if not re.match(r"^[A-Za-z0-9_]{3,20}$", username):
        raise ValidationError(
            "Username must be 3-20 chars (letters, numbers, underscore)."
        )
    return username


def validate_email(email: str) -> str:
    email = validate_non_empty(email, "Email")
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise ValidationError("Invalid email format.")
    return email


def validate_password(password: str) -> str:
    if not password or len(password) < 6:
        raise ValidationError("Password must be at least 6 characters.")
    return password


def validate_int(value: str, field_name: str) -> int:
    """Validate and convert a string to int."""
    try:
        return int(value)
    except (ValueError, TypeError):
        raise ValidationError(f"{field_name} must be a valid number.")