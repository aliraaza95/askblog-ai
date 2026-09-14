"""Contact form submission and notification workflow."""

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from flask.typing import ResponseReturnValue
from sqlalchemy.exc import SQLAlchemyError

from askblog_ai.contact.email_service import (
    EmailDeliveryError,
    send_contact_notification,
)
from askblog_ai.extensions import db
from askblog_ai.models import Contact

contact_bp = Blueprint("contact", __name__)


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact() -> ResponseReturnValue:
    """Display the contact form or process a submitted inquiry."""
    if request.method != "POST":
        return render_template("contact/contact.html")

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone_number = request.form.get("phone_number", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please complete all required fields.", "danger")
        return render_template("contact/contact.html")

    submission = Contact(
        name=name,
        email=email,
        phone_number=phone_number or None,
        message=message,
    )

    # Commit first so notification failures do not discard the message.
    try:
        db.session.add(submission)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
        current_app.logger.exception("Failed to store contact submission")

        flash(
            "Your message could not be submitted. Please try again.",
            "danger",
        )
        return render_template("contact/contact.html"), 500

    try:
        email_id = send_contact_notification(submission)
    except EmailDeliveryError:
        current_app.logger.exception(
            "Failed to send notification for contact submission %s",
            submission.id,
        )
    else:
        current_app.logger.info(
            "Resend accepted contact notification: "
            "submission_id=%s email_id=%s",
            submission.id,
            email_id,
        )

    flash("Your message has been submitted successfully.", "success")
    return redirect(url_for("contact.contact"))
