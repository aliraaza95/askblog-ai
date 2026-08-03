import resend
from flask import current_app


class EmailDeliveryError(RuntimeError):
    """Raised when Resend cannot accept an email notification."""


def send_contact_notification(contact) -> str:
    resend.api_key = current_app.config["RESEND_API_KEY"]

    email: resend.Emails.SendParams = {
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
        response: resend.Emails.SendResponse = resend.Emails.send(email)
    except Exception as error:
        raise EmailDeliveryError(
            "Resend could not accept the email notification."
        ) from error

    return response["id"]
