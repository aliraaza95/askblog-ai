"""WSGI entry point for Ask Blog AI."""

from askblog_ai import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
