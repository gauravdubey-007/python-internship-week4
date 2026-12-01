"""Practice 3: Automate personalized email sending with smtplib.

Reads names and emails from students_emails.csv and sends each person a
personalized message.

SAFE BY DEFAULT: if SENDER_EMAIL and APP_PASSWORD are not set, the program
only PRINTS the emails (dry run) and sends nothing.

To really send (Gmail example):
  1. Turn on 2-Step Verification in your Google account.
  2. Create an "App password" (Google Account -> Security -> App passwords).
  3. Set environment variables (never write the password in the code):
       Windows (cmd):  set SENDER_EMAIL=you@gmail.com
                       set APP_PASSWORD=your_app_password
       Mac/Linux:      export SENDER_EMAIL=you@gmail.com
                       export APP_PASSWORD=your_app_password
  4. Run:  python p3_email_sender.py
"""

import csv
import os
import smtplib
from email.message import EmailMessage

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students_emails.csv")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SUBJECT = "Hello {name}, welcome to the Python course!"
MESSAGE = (
    "Hi {name},\n\n"
    "This is a personalized message sent using Python's smtplib.\n"
    "Keep practicing and happy coding!\n\n"
    "Regards,\n{sender}"
)


def read_contacts(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build_message(sender, name, email):
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = email
    msg["Subject"] = SUBJECT.format(name=name)
    msg.set_content(MESSAGE.format(name=name, sender=sender))
    return msg


def main():
    sender = os.environ.get("SENDER_EMAIL")
    password = os.environ.get("APP_PASSWORD")
    dry_run = not (sender and password)

    try:
        contacts = read_contacts(CSV_FILE)
    except FileNotFoundError:
        print("Error: students_emails.csv not found.")
        return

    if dry_run:
        print("DRY RUN: SENDER_EMAIL / APP_PASSWORD not set. Nothing will be sent.\n")
        sender = "you@example.com"

    messages = [build_message(sender, c["name"], c["email"]) for c in contacts]

    if dry_run:
        for msg in messages:
            print(f"To: {msg['To']}\nSubject: {msg['Subject']}\n\n{msg.get_content()}")
            print("-" * 40)
        print(f"{len(messages)} email(s) prepared (not sent).")
        return

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(sender, password)
            for msg in messages:
                server.send_message(msg)
                print(f"Sent to {msg['To']}")
    except smtplib.SMTPAuthenticationError:
        print("Login failed. Check your email and App Password.")
    except (smtplib.SMTPException, OSError) as e:
        print(f"Could not send emails: {e}")


if __name__ == "__main__":
    main()
