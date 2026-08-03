import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import SQLAlchemyError

from extensions import db, migrate
from models import Contact
from services.email_service import EmailDeliveryError, send_contact_notification


load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.config["RESEND_API_KEY"] = os.environ["RESEND_API_KEY"]
app.config["CONTACT_FROM_EMAIL"] = os.environ["CONTACT_FROM_EMAIL"]
app.config["BLOG_OWNER_EMAIL"] = os.environ["BLOG_OWNER_EMAIL"]

db.init_app(app)
migrate.init_app(app, db)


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

        try:
            db.session.add(submission)
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
            app.logger.exception("Failed to store contact submission")

            flash(
                "Your message could not be submitted. Please try again.",
                "danger",
            )
            return render_template("contact.html"), 500

        try:
            email_id = send_contact_notification(submission)
        except EmailDeliveryError:
            app.logger.exception(
                "Failed to send notification for contact submission %s",
                submission.id,
            )
        else:
            app.logger.info(
                "Resend accepted contact notification: "
                "submission_id=%s email_id=%s",
                submission.id,
                email_id,
            )

        flash(
            "Your message has been submitted successfully.",
            "success",
        )
        return redirect(url_for("contact"))

    return render_template("contact.html")


@app.route("/post")
def post():
    return render_template("post.html")


if __name__ == "__main__":
    app.run()
