"""Export posts to PDF. Uses fpdf2 if available, else plain-text fallback."""
import os
from config import EXPORT_DIR
from models.post import Post
from models.comment import Comment


def export_post_to_pdf(post_id):
    post = Post.get_by_id(post_id)
    comments = Comment.for_post(post_id)
    os.makedirs(EXPORT_DIR, exist_ok=True)

    try:
        from fpdf import FPDF
    except ImportError:
        # Fallback: text export
        path = os.path.join(EXPORT_DIR, f"post_{post_id}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"{post.title}\nBy {post.author} | {post.created_at}\n\n")
            f.write(post.content + "\n\nComments:\n")
            for c in comments:
                f.write(f"- {c.commenter}: {c.message}\n")
        print(f"⚠ fpdf2 not installed. Exported as text: {path}")
        return path

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 10, post.title)
    pdf.set_font("Helvetica", "I", 10)
    pdf.cell(0, 8, f"By {post.author} | {post.category or 'Uncategorized'} | "
                   f"{post.created_at}", ln=True)
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 12)
    pdf.multi_cell(0, 8, post.content)
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "Comments:", ln=True)
    pdf.set_font("Helvetica", "", 11)
    if comments:
        for c in comments:
            pdf.multi_cell(0, 7, f"- {c.commenter}: {c.message}")
    else:
        pdf.cell(0, 7, "No comments.", ln=True)

    path = os.path.join(EXPORT_DIR, f"post_{post_id}.pdf")
    pdf.output(path)
    print(f"✅ PDF exported to: {path}")
    return path