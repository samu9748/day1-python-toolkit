
import smtplib
from email.message import EmailMessage
from email.utils import formataddr

from email_config import (
    EMAIL_ADDRESS,
    EMAIL_PASSWORD,
    SMTP_SERVER,
    SMTP_PORT
)


def send_email(to_email, subject, message, html_message=None):

    if not EMAIL_ADDRESS or not EMAIL_PASSWORD:
        print("Email credentials are missing. Check your .env file.")
        return False

    email = EmailMessage()

    email["From"] = formataddr(("Python Email Automation", EMAIL_ADDRESS))
    email["To"] = to_email
    email["Subject"] = subject

    email.set_content(message)

    if html_message:
        email.add_alternative(html_message, subtype="html")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(email)

        print(f"Email sent successfully to {to_email}")
        return True

    except (smtplib.SMTPException, OSError) as error:
        print(f"Email sending failed: {error}")
        return False


if __name__ == "__main__":

    recipient = "recipient@example.com"

    subject = "Python Email Automation Test"

    message = """
    Hello,

    This is a test email from our Python Email Automation project.

    Regards,
    Python Automation System
    """

    html_message = """
    <html>
        <body>
            <h2>Hello!</h2>
            <p>This is a test email from our Python project.</p>
            <p><b>Regards,</b><br>Python Automation System</p>
        </body>
    </html>
    """

    send_email(
        recipient,
        subject,
        message,
        html_message
    )
