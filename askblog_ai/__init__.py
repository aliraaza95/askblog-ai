"""Application factory for Ask Blog AI."""

from datetime import datetime, timezone
from importlib import import_module

from flask import Flask

from askblog_ai.extensions import db, migrate
from config import Config


def create_app(config_class: type[Config] = Config) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    db.init_app(app)

    # Load model definitions for migration discovery.
    import_module("askblog_ai.models")

    migrate.init_app(app, db)

    from askblog_ai.cli import seed_dev
    from askblog_ai.contact.routes import contact_bp
    from askblog_ai.pages.routes import pages_bp
    from askblog_ai.posts.routes import posts_bp

    app.register_blueprint(pages_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(posts_bp)

    app.cli.add_command(seed_dev)

    @app.context_processor
    def inject_current_year() -> dict[str, int]:
        """Add the current UTC year to the template context."""
        return {"current_year": datetime.now(timezone.utc).year}

    return app
