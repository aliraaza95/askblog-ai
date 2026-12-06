"""Command-line utilities for application development."""

from secrets import token_urlsafe
from typing import TypedDict

import click
from flask import current_app
from flask.cli import with_appcontext
from sqlalchemy import or_, select
from werkzeug.security import generate_password_hash

from askblog_ai.extensions import db
from askblog_ai.models import Post, User


class SamplePost(TypedDict):
    """Define the structure of a sample development post."""

    title: str
    slug: str
    content: str
    is_published: bool


@click.command("seed-dev")
@with_appcontext
def seed_dev() -> None:
    """Populate the database with sample development records."""
    if not current_app.debug:
        raise click.ClickException(
            "Development seeding requires debug mode."
        )

    click.confirm(
        f"Insert development records into "
        f"'{db.engine.url.database}'?",
        abort=True,
    )

    username = "askblog_dev_author"
    email = "author@askblog.invalid"

    user_statement = select(User).where(
        or_(
            User.username == username,
            User.email == email,
        )
    )

    users = db.session.scalars(user_statement).all()

    if users:
        if (
            len(users) != 1
            or users[0].username != username
            or users[0].email != email
        ):
            raise click.ClickException(
                "Development author conflicts with an existing user."
            )

        author = users[0]
    else:
        author = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(token_urlsafe(32)),
        )

        db.session.add(author)
        db.session.flush()

    sample_posts: list[SamplePost] = [
        {
            "title": "Introduction to Python",
            "slug": "introduction-to-python",
            "content": (
                "Python is a general-purpose programming language "
                "known for its readability and simplicity.\n\n"
                "It is widely used in web development, automation, "
                "data science, and artificial intelligence."
            ),
            "is_published": True,
        },
        {
            "title": "Understanding Machine Learning",
            "slug": "understanding-machine-learning",
            "content": (
                "Machine learning enables computer systems to learn "
                "patterns from data.\n\n"
                "Common approaches include supervised learning, "
                "unsupervised learning, and reinforcement learning."
            ),
            "is_published": True,
        },
        {
            "title": "Getting Started with AWS",
            "slug": "getting-started-with-aws",
            "content": (
                "Amazon Web Services provides cloud computing "
                "services for building scalable applications.\n\n"
                "This article is currently being prepared."
            ),
            "is_published": False,
        },
    ]

    created_count = 0

    for data in sample_posts:
        post_statement = select(Post).where(
            Post.slug == data["slug"]
        )

        existing_post = db.session.scalar(post_statement)

        if existing_post is not None:
            if existing_post.author_id != author.id:
                raise click.ClickException(
                    f"Article slug already belongs to another author: "
                    f"{data['slug']}"
                )

            continue

        post = Post(
            title=data["title"],
            slug=data["slug"],
            content=data["content"],
            is_published=data["is_published"],
            author=author,
        )

        db.session.add(post)
        created_count += 1

    db.session.commit()

    click.echo(
        f"Development seeding completed. "
        f"{created_count} new posts created."
    )
