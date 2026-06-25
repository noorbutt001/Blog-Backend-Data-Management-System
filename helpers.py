"""Small helper utilities."""
from datetime import datetime


def now_iso() -> str:
    """Return the current timestamp as an ISO string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def paginate(items: list, page: int, per_page: int):
    """Return a slice of items for the given page and total page count."""
    total_pages = max(1, (len(items) + per_page - 1) // per_page)
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    return items[start:start + per_page], total_pages, page


def print_header(title: str):
    line = "=" * 50
    print(f"\n{line}\n{title.center(50)}\n{line}")