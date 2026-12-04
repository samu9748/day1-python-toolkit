
import smtplib
from email.message import EmailMessage
from email_config import EMAIL_ADDRESS, EMAIL_PASSWORD

def send_email(receiver, subject, body):

    msg = EmailMessage()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)

        print("Email sent successfully!")

    except Exception as e:
        print("Error:", e)


# Test email
send_email(
    receiver="samarththorushe96@gmail.com",
    subject="My First Automated Email",
    body="Hello! This is my first email sent using Python."
)
