"""Routes for the home, about, and sample post pages."""

from flask import Blueprint, render_template

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/")
def home() -> str:
    """Render the home page."""
    return render_template("pages/home.html")


@pages_bp.route("/about")
def about() -> str:
    """Render the about page."""
    return render_template("pages/about.html")


@pages_bp.route("/post")
def sample_post() -> str:
    """Render the sample post page."""
    return render_template("pages/sample_post.html")
