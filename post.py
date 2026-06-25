"""Post model and database operations."""
from database import get_connection
from utils.helpers import now_iso
from utils.validators import validate_non_empty, ValidationError


class Post:
    def __init__(self, row):
        self.id = row["id"]
        self.title = row["title"]
        self.content = row["content"]
        self.author_id = row["author_id"]
        self.category = row["category"]
        self.tags = row["tags"]
        self.likes = row["likes"]
        self.dislikes = row["dislikes"]
        self.created_at = row["created_at"]
        self.updated_at = row["updated_at"]
        # Joined author name (optional)
        self.author = row["author"] if "author" in row.keys() else None

    # ---------- CREATE ----------
    @staticmethod
    def create(title, content, author_id, category="", tags=""):
        title = validate_non_empty(title, "Title")
        content = validate_non_empty(content, "Content")
        with get_connection() as conn:
            cur = conn.execute(
                """INSERT INTO posts
                   (title, content, author_id, category, tags, created_at)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (title, content, author_id, category.strip(),
                 tags.strip(), now_iso())
            )
            return cur.lastrowid

    # ---------- READ ----------
    @staticmethod
    def _base_query():
        return """
            SELECT p.*, u.username AS author
            FROM posts p
            JOIN users u ON p.author_id = u.id
        """

    @staticmethod
    def get_by_id(post_id):
        with get_connection() as conn:
            row = conn.execute(
                Post._base_query() + " WHERE p.id = ?", (post_id,)
            ).fetchone()
        if not row:
            raise ValidationError(f"No post found with ID {post_id}.")
        return Post(row)

    @staticmethod
    def all_posts():
        with get_connection() as conn:
            rows = conn.execute(
                Post._base_query() + " ORDER BY p.created_at DESC"
            ).fetchall()
        return [Post(r) for r in rows]

    @staticmethod
    def search(keyword):
        kw = f"%{keyword}%"
        with get_connection() as conn:
            rows = conn.execute(
                Post._base_query() +
                """ WHERE p.title LIKE ? OR p.content LIKE ? OR p.tags LIKE ?
                    ORDER BY p.created_at DESC""",
                (kw, kw, kw)
            ).fetchall()
        return [Post(r) for r in rows]

    @staticmethod
    def by_category(category):
        with get_connection() as conn:
            rows = conn.execute(
                Post._base_query() +
                " WHERE p.category = ? ORDER BY p.created_at DESC",
                (category,)
            ).fetchall()
        return [Post(r) for r in rows]

    @staticmethod
    def by_author(author_id):
        with get_connection() as conn:
            rows = conn.execute(
                Post._base_query() +
                " WHERE p.author_id = ? ORDER BY p.created_at DESC",
                (author_id,)
            ).fetchall()
        return [Post(r) for r in rows]

    # ---------- UPDATE ----------
    @staticmethod
    def update(post_id, title=None, content=None, category=None, tags=None):
        post = Post.get_by_id(post_id)  # raises if missing
        new_title = validate_non_empty(title, "Title") if title else post.title
        new_content = validate_non_empty(content, "Content") if content else post.content
        new_category = category if category is not None else post.category
        new_tags = tags if tags is not None else post.tags

        with get_connection() as conn:
            conn.execute(
                """UPDATE posts SET title=?, content=?, category=?, tags=?,
                   updated_at=? WHERE id=?""",
                (new_title, new_content, new_category, new_tags,
                 now_iso(), post_id)
            )

    # ---------- DELETE ----------
    @staticmethod
    def delete(post_id):
        Post.get_by_id(post_id)  # validate existence
        with get_connection() as conn:
            conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))

    # ---------- LIKE / DISLIKE ----------
    @staticmethod
    def like(post_id):
        Post.get_by_id(post_id)
        with get_connection() as conn:
            conn.execute(
                "UPDATE posts SET likes = likes + 1 WHERE id = ?", (post_id,)
            )

    @staticmethod
    def dislike(post_id):
        Post.get_by_id(post_id)
        with get_connection() as conn:
            conn.execute(
                "UPDATE posts SET dislikes = dislikes + 1 WHERE id = ?", (post_id,)
            )