"""Comment-related convenience operations."""
from models.comment import Comment
from models.post import Post


def add_comment_flow(post_id, commenter, message):
    Post.get_by_id(post_id)          # validates post exists
    Comment.add(post_id, commenter, message)


def list_comments(post_id):
    Post.get_by_id(post_id)
    return Comment.for_post(post_id)