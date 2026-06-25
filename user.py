"""User model and database operations."""
from database import get_connection
from services.auth_service import hash_password, verify_password
from utils.helpers import now_iso
from utils.validators import (
    validate_username, validate_email, validate_password, ValidationError
)


class User:
    def __init__(self, row):
        self.id = row["id"]
        self.username = row["username"]
        self.email = row["email"]
        self.is_admin = bool(row["is_admin"])
        self.created_at = row["created_at"]

    @staticmethod
    def register(username, email, password, is_admin=False):
        """Register a new user. Returns the created User."""
        username = validate_username(username)
        email = validate_email(email)
        validate_password(password)

        pwd_hash, salt = hash_password(password)
        with get_connection() as conn:
            try:
                cur = conn.execute(
                    """INSERT INTO users
                       (username, email, password_hash, salt, is_admin, created_at)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (username, email, pwd_hash, salt, int(is_admin), now_iso())
                )
            except Exception as e:
                if "UNIQUE" in str(e):
                    raise ValidationError("Username or email already exists.")
                raise
            user_id = cur.lastrowid

        return User.get_by_id(user_id)

    @staticmethod
    def login(username, password):
        """Authenticate a user. Returns User or None."""
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE username = ?", (username,)
            ).fetchone()

        if row and verify_password(password, row["password_hash"], row["salt"]):
            return User(row)
        return None

    @staticmethod
    def get_by_id(user_id):
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE id = ?", (user_id,)
            ).fetchone()
        return User(row) if row else None

    @staticmethod
    def all_users():
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM users ORDER BY id"
            ).fetchall()
        return [User(r) for r in rows]

    def post_count(self):
        with get_connection() as conn:
            row = conn.execute(
                "SELECT COUNT(*) AS c FROM posts WHERE author_id = ?", (self.id,)
            ).fetchone()
        return row["c"]