"""Routes for displaying published blog posts."""

from flask import Blueprint, abort, render_template
from sqlalchemy import select
from sqlalchemy.orm import joinedload

from askblog_ai.extensions import db
from askblog_ai.models import Post


posts_bp = Blueprint(
    "posts",
    __name__,
    url_prefix="/posts",
)


@posts_bp.get("/<string:slug>")
def detail(slug: str) -> str:
    """Render a published blog post using its unique slug."""
    statement = (
        select(Post)
        .options(joinedload(Post.author))
        .where(
            Post.slug == slug,
            Post.is_published.is_(True),
        )
    )

    post = db.session.scalar(statement)

    if post is None:
        abort(404)

    return render_template(
        "posts/detail.html",
        post=post,
    )
