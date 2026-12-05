import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

print("Sender:", SENDER_EMAIL)
print("Password loaded:", EMAIL_PASSWORD is not None)

ALERT_RECIPIENTS = [
    "kris_gray@hotmail.co.uk",
    "stuartbrown585@yahoo.co.uk"
]

def send_alert(subject, body):

    msg = EmailMessage()

    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = ", ".join(ALERT_RECIPIENTS)

    msg.set_content(body)

    try:
        print("Connecting to AOL SMTP...")

        with smtplib.SMTP_SSL("smtp.aol.com", 465) as smtp:
            print("Connected")

            smtp.login(SENDER_EMAIL, EMAIL_PASSWORD)
            print("Logged in successfully")

            smtp.send_message(msg)
            print("Email sent!")

    except Exception as e:
        print("ERROR TYPE:", type(e).__name__)
        print("ERROR:", e)

print("Sending test email...")

send_alert(
    "BRS Test",
    "If you got this email, the alert system is working!"
)

print("Done!")