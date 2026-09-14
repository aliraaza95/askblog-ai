"""Shared database and migration extensions."""

from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class ModelBase(DeclarativeBase):
    """Define the typed base class for application models."""


db = SQLAlchemy(model_class=ModelBase)
migrate = Migrate()
