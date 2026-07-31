import os

from dotenv import load_dotenv
from flask import Flask, render_template

from extensions import db, migrate

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


db.init_app(app)
migrate.init_app(app, db)

# Import models after initializing db so Flask-Migrate can detect them.
import models  # noqa: E402, F401


# @app.route("/")
# def hello():
#     return "Test Endpoint!"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/post")
def post():
    return render_template("post.html")


if __name__ == "__main__":
    app.run(debug=True)
