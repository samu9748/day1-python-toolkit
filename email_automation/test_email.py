
import smtplib
import ssl
from email_config import EMAIL_ADDRESS, EMAIL_PASSWORD

try:
    print("Connecting to Gmail...")

    context = ssl.create_default_context()

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as server:
        server.set_debuglevel(1)

        server.ehlo()
        server.starttls(context=context)
        server.ehlo()

        print("TLS connection established!")

        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        print("Gmail SMTP connection successful!")

except Exception as e:
    print("Error type:", type(e).__name__)
    print("Error details:", e)
