"""Comment model and database operations."""
from database import get_connection
from utils.helpers import now_iso
from utils.validators import validate_non_empty


class Comment:
    def __init__(self, row):
        self.id = row["id"]
        self.post_id = row["post_id"]
        self.commenter = row["commenter"]
        self.message = row["message"]
        self.created_at = row["created_at"]

    @staticmethod
    def add(post_id, commenter, message):
        commenter = validate_non_empty(commenter, "Commenter name")
        message = validate_non_empty(message, "Message")
        with get_connection() as conn:
            conn.execute(
                """INSERT INTO comments (post_id, commenter, message, created_at)
                   VALUES (?, ?, ?, ?)""",
                (post_id, commenter, message, now_iso())
            )

    @staticmethod
    def for_post(post_id):
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM comments WHERE post_id = ? ORDER BY created_at",
                (post_id,)
            ).fetchall()
        return [Comment(r) for r in rows]