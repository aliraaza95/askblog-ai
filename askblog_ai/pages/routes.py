"""Routes for the home and about pages."""

from flask import Blueprint, render_template
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from askblog_ai.extensions import db
from askblog_ai.models import Post


pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def home() -> str:
    """Render the homepage with published blog posts."""
    statement = (
        select(Post)
        .options(joinedload(Post.author))
        .where(Post.is_published.is_(True))
        .order_by(
            Post.created_at.desc(),
            Post.id.desc(),
        )
    )

    posts = db.session.scalars(statement).all()

    return render_template(
        "pages/home.html",
        posts=posts,
    )


@pages_bp.route("/about")
def about() -> str:
    """Render the about page."""
    return render_template("pages/about.html")
