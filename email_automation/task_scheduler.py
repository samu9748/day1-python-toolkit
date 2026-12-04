import time
from datetime import datetime
from send_email import send_email

def scheduled_email():
    print("Sending scheduled email...")

    send_email(
        receiver="samarththorushe96@gmail.com",
        subject="Scheduled Email",
        body="Hello! This email was sent automatically using Python Scheduler."
    )

print("Email Scheduler Started!")

while True:
    current_time = datetime.now()

    if current_time.hour == 11 and current_time.minute == 55 and current_time.second == 0:
        scheduled_email()
        time.sleep(60)

    time.sleep(1)