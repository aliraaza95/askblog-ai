"""Environment-based application configuration."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Define application, database, and email settings."""

    SECRET_KEY: str = os.environ["SECRET_KEY"]

    SQLALCHEMY_DATABASE_URI: str = os.environ["DATABASE_URL"]
    SQLALCHEMY_TRACK_MODIFICATIONS: bool = False

    RESEND_API_KEY: str = os.environ["RESEND_API_KEY"]
    CONTACT_FROM_EMAIL: str = os.environ["CONTACT_FROM_EMAIL"]
    BLOG_OWNER_EMAIL: str = os.environ["BLOG_OWNER_EMAIL"]
