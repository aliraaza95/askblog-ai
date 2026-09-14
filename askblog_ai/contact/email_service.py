"""Resend email notifications for contact submissions."""

import resend
from flask import current_app

from askblog_ai.models import Contact


class EmailDeliveryError(RuntimeError):
    """Raised when Resend cannot accept a contact notification."""


def send_contact_notification(contact: Contact) -> str:
    """Send a contact notification and return its Resend email ID.

    Raises:
        EmailDeliveryError: If sending the notification fails.
    """
    resend.api_key = current_app.config["RESEND_API_KEY"]

    email_params: resend.Emails.SendParams = {
        "from": current_app.config["CONTACT_FROM_EMAIL"],
        "to": [current_app.config["BLOG_OWNER_EMAIL"]],
        "reply_to": contact.email,
        "subject": "New Ask Blog AI contact inquiry",
        "text": (
            "A new contact form inquiry has been received.\n\n"
            f"Submission ID: {contact.id}\n"
            f"Name: {contact.name}\n"
            f"Email: {contact.email}\n"
            f"Phone: {contact.phone_number or 'Not provided'}\n\n"
            "Message:\n"
            f"{contact.message}"
        ),
    }

    try:
        response: resend.Emails.SendResponse = resend.Emails.send(
            email_params
        )
    except Exception as error:
        raise EmailDeliveryError(
            "Resend could not accept the email notification."
        ) from error

    return response["id"]
