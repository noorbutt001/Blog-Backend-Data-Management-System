"""Presentation/business logic for posts (formatting + pagination)."""
from models.post import Post
from models.comment import Comment
from utils.helpers import paginate, print_header
from config import POSTS_PER_PAGE


def render_post_summary(post):
    return (f"[{post.id}] {post.title}  |  by {post.author}  |  "
            f"{post.category or 'Uncategorized'}  |  "
            f"👍 {post.likes}  👎 {post.dislikes}  |  {post.created_at}")


def render_post_full(post):
    comments = Comment.for_post(post.id)
    lines = [
        "-" * 50,
        f"ID       : {post.id}",
        f"Title    : {post.title}",
        f"Author   : {post.author}",
        f"Category : {post.category or 'Uncategorized'}",
        f"Tags     : {post.tags or '-'}",
        f"Likes    : {post.likes}   Dislikes: {post.dislikes}",
        f"Created  : {post.created_at}",
        f"Updated  : {post.updated_at or '-'}",
        "-" * 50,
        post.content,
        "-" * 50,
        f"Comments ({len(comments)}):",
    ]
    if comments:
        for c in comments:
            lines.append(f"  💬 {c.commenter} ({c.created_at}): {c.message}")
    else:
        lines.append("  No comments yet.")
    return "\n".join(lines)


def display_paginated(posts, title="Posts"):
    """Interactive paginated listing of posts."""
    if not posts:
        print("\nNo posts found.")
        return

    page = 1
    while True:
        print_header(title)
        slice_, total_pages, page = paginate(posts, page, POSTS_PER_PAGE)
        for p in slice_:
            print(render_post_summary(p))
        print(f"\nPage {page}/{total_pages}")
        if total_pages == 1:
            input("\nPress Enter to continue...")
            break
        choice = input("[N]ext, [P]rev, [Q]uit listing: ").strip().lower()
        if choice == "n":
            page += 1
        elif choice == "p":
            page -= 1
        elif choice == "q":
            break