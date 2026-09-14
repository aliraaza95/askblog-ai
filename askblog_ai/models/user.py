"""User account model."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from askblog_ai.extensions import ModelBase

if TYPE_CHECKING:
    from askblog_ai.models.contact import Contact
    from askblog_ai.models.post import Post


class User(ModelBase):
    """Store account details and related posts and inquiries."""

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        unique=True,
        index=True,
    )
    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        unique=True,
        index=True,
    )
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )

    posts: Mapped[list[Post]] = relationship(
        "Post",
        back_populates="author",
        cascade="all, delete-orphan",
        lazy="select",
    )

    contacts: Mapped[list[Contact]] = relationship(
        "Contact",
        back_populates="user",
    )

    def __repr__(self) -> str:
        """Return a concise representation of the user."""
        return f"<User {self.username}>"
