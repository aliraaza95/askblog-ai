import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

from extensions import db, migrate

from models import Contact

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


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone_number = request.form.get("phone_number", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please complete all required fields.", "danger")
            return render_template("contact.html")

        submission = Contact(
            name=name,
            email=email,
            phone_number=phone_number or None,
            message=message,
        )

        db.session.add(submission)
        db.session.commit()

        flash("Your message has been submitted successfully.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/post")
def post():
    return render_template("post.html")


if __name__ == "__main__":
    app.run(debug=True)
