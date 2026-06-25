"""
Blog Backend Data Management System
Entry point with CLI menu.
"""
from database import init_db
from models.user import User
from models.post import Post
from utils.validators import ValidationError, validate_int
from utils.helpers import print_header
from services.post_service import (
    display_paginated, render_post_full
)
from services.comment_service import add_comment_flow, list_comments
from services.pdf_service import export_post_to_pdf


current_user = None  # session


# ---------------- INPUT HELPERS ----------------
def prompt(text):
    return input(text).strip()


def safe(func):
    """Decorator to catch validation/db errors gracefully."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValidationError as e:
            print(f"\n❌ {e}")
        except Exception as e:
            print(f"\n⚠ Unexpected error: {e}")
    return wrapper


# ---------------- AUTH ----------------
@safe
def register():
    print_header("Register")
    username = prompt("Username: ")
    email = prompt("Email: ")
    password = prompt("Password: ")
    make_admin = prompt("Make admin? (y/N): ").lower() == "y"
    user = User.register(username, email, password, make_admin)
    print(f"\n✅ Registered successfully! Welcome, {user.username}.")


@safe
def login():
    global current_user
    print_header("Login")
    username = prompt("Username: ")
    password = prompt("Password: ")
    user = User.login(username, password)
    if user:
        current_user = user
        print(f"\n✅ Logged in as {user.username}"
              f"{' (admin)' if user.is_admin else ''}.")
    else:
        print("\n❌ Invalid credentials.")


def logout():
    global current_user
    current_user = None
    print("\n👋 Logged out.")


def require_login():
    if current_user is None:
        print("\n🔒 Please login first.")
        return False
    return True


# ---------------- POSTS ----------------
@safe
def create_post():
    if not require_login():
        return
    print_header("Create Post")
    title = prompt("Title: ")
    print("Content (end with a single '.' on a new line):")
    lines = []
    while True:
        line = input()
        if line.strip() == ".":
            break
        lines.append(line)
    content = "\n".join(lines)
    category = prompt("Category: ")
    tags = prompt("Tags (comma separated): ")
    pid = Post.create(title, content, current_user.id, category, tags)
    print(f"\n✅ Post created with ID {pid}.")


@safe
def view_posts():
    posts = Post.all_posts()
    display_paginated(posts, "All Posts")


@safe
def view_single_post():
    pid = validate_int(prompt("Enter Post ID: "), "Post ID")
    post = Post.get_by_id(pid)
    print(render_post_full(post))
    input("\nPress Enter to continue...")


@safe
def edit_post():
    if not require_login():
        return
    pid = validate_int(prompt("Post ID to edit: "), "Post ID")
    post = Post.get_by_id(pid)
    if post.author_id != current_user.id and not current_user.is_admin:
        print("\n🔒 You can only edit your own posts.")
        return
    print("Leave blank to keep current value.")
    title = prompt(f"Title [{post.title}]: ") or None
    content = prompt("New content (blank=keep): ") or None
    category = prompt(f"Category [{post.category}]: ") or None
    tags = prompt(f"Tags [{post.tags}]: ") or None
    Post.update(pid, title, content, category, tags)
    print("\n✅ Post updated.")


@safe
def delete_post():
    if not require_login():
        return
    pid = validate_int(prompt("Post ID to delete: "), "Post ID")
    post = Post.get_by_id(pid)
    if post.author_id != current_user.id and not current_user.is_admin:
        print("\n🔒 You can only delete your own posts.")
        return
    if prompt(f"Delete '{post.title}'? (y/N): ").lower() == "y":
        Post.delete(pid)
        print("\n🗑 Post deleted.")


# ---------------- COMMENTS ----------------
@safe
def add_comment():
    pid = validate_int(prompt("Post ID to comment on: "), "Post ID")
    name = current_user.username if current_user else prompt("Your name: ")
    message = prompt("Comment: ")
    add_comment_flow(pid, name, message)
    print("\n✅ Comment added.")


@safe
def view_comments():
    pid = validate_int(prompt("Post ID: "), "Post ID")
    comments = list_comments(pid)
    print_header(f"Comments for Post {pid}")
    if not comments:
        print("No comments yet.")
    for c in comments:
        print(f"💬 {c.commenter} ({c.created_at}): {c.message}")
    input("\nPress Enter to continue...")


# ---------------- BONUS FEATURES ----------------
@safe
def search_posts():
    kw = prompt("Search keyword: ")
    display_paginated(Post.search(kw), f"Search: '{kw}'")


@safe
def filter_category():
    cat = prompt("Category: ")
    display_paginated(Post.by_category(cat), f"Category: {cat}")


@safe
def like_dislike():
    pid = validate_int(prompt("Post ID: "), "Post ID")
    choice = prompt("[L]ike or [D]islike? ").lower()
    if choice == "l":
        Post.like(pid)
        print("👍 Liked!")
    elif choice == "d":
        Post.dislike(pid)
        print("👎 Disliked!")


@safe
def view_profile():
    if not require_login():
        return
    print_header("My Profile")
    print(f"Username : {current_user.username}")
    print(f"Email    : {current_user.email}")
    print(f"Admin    : {current_user.is_admin}")
    print(f"Joined   : {current_user.created_at}")
    print(f"Posts    : {current_user.post_count()}")
    display_paginated(Post.by_author(current_user.id), "My Posts")


@safe
def export_pdf():
    pid = validate_int(prompt("Post ID to export: "), "Post ID")
    export_post_to_pdf(pid)


@safe
def admin_panel():
    if not require_login() or not current_user.is_admin:
        print("\n🔒 Admin access required.")
        return
    print_header("Admin Panel")
    print(f"Total users : {len(User.all_users())}")
    print(f"Total posts : {len(Post.all_posts())}")
    print("\n--- Users ---")
    for u in User.all_users():
        print(f"[{u.id}] {u.username} | {u.email} | "
              f"{'ADMIN' if u.is_admin else 'user'} | posts: {u.post_count()}")


# ---------------- MENU ----------------
def main_menu():
    init_db()
    actions = {
        "1": create_post,
        "2": view_posts,
        "3": view_single_post,
        "4": edit_post,
        "5": delete_post,
        "6": add_comment,
        "7": view_comments,
        "8": search_posts,
        "9": filter_category,
        "10": like_dislike,
        "11": register,
        "12": login,
        "13": logout,
        "14": view_profile,
        "15": export_pdf,
        "16": admin_panel,
    }

    while True:
        status = (f"Logged in as: {current_user.username}"
                  if current_user else "Not logged in")
        print_header("BLOG BACKEND SYSTEM")
        print(f"  ({status})\n")
        print("  1. Create Post          9. Filter by Category")
        print("  2. View Posts          10. Like/Dislike Post")
        print("  3. View Single Post    11. Register")
        print("  4. Edit Post           12. Login")
        print("  5. Delete Post         13. Logout")
        print("  6. Add Comment         14. My Profile")
        print("  7. View Comments       15. Export Post to PDF")
        print("  8. Search Posts        16. Admin Panel")
        print("  0. Exit")
        choice = prompt("\nSelect option: ")

        if choice == "0":
            print("\n👋 Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("\n❌ Invalid option.")


if __name__ == "__main__":
    main_menu()