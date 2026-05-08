import pandas as pd
import smtplib
import os
import logging

from email.message import EmailMessage
from dotenv import load_dotenv
from datetime import datetime

# =========================
# LOAD ENV VARIABLES
# =========================

load_dotenv()

# =========================
# CONFIGURATION
# =========================

DRY_RUN = False

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# =========================
# LOGGING SETUP
# =========================

logging.basicConfig(
    filename="logs/email_logs.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =========================
# LOAD DATA
# =========================

contacts = pd.read_csv("data/contacts.csv")
reminders = pd.read_csv("data/reminders.csv")

contacts.columns = contacts.columns.str.strip()
reminders.columns = reminders.columns.str.strip()

# =========================
# LOAD EMAIL TEMPLATE
# =========================

with open("templates/email_template.txt", "r") as file:
    template = file.read()

# =========================
# REPORT STORAGE
# =========================

report_data = []

# =========================
# EMAIL FUNCTION
# =========================

def send_email(to_email, subject, body):

    try:

        print(f"\nSending email to {to_email}")

        # DRY RUN MODE
        if DRY_RUN:

            print(f"[DRY RUN] Email would be sent to: {to_email}")

            logging.info(f"DRY RUN SUCCESS -> {to_email}")

            return "DRY_RUN_SUCCESS"

        # CREATE EMAIL
        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email

        msg.set_content(body)

        # SMTP CONNECTION
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:

            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

            smtp.send_message(msg)

        logging.info(f"SUCCESS -> {to_email}")

        return "SUCCESS"

    except Exception as e:

        logging.error(f"FAILED -> {to_email} -> {str(e)}")

        print(f"FAILED -> {str(e)}")

        return f"FAILED -> {str(e)}"

# =========================
# MAIN AUTOMATION
# =========================

print("\nEMAIL AUTOMATION SYSTEM STARTED\n")

for index, contact in contacts.iterrows():

    name = contact["name"]
    email = contact["email"]

    reminder = reminders.iloc[index]

    reminder_type = reminder["reminder_type"]
    reminder_date = reminder["date"]

    personalized_email = template.format(
        name=name,
        reminder_type=reminder_type,
        reminder_date=reminder_date
    )

    subject = f"{reminder_type} Reminder"

    status = send_email(
        email,
        subject,
        personalized_email
    )

    report_data.append({
        "name": name,
        "email": email,
        "reminder_type": reminder_type,
        "status": status,
        "timestamp": datetime.now()
    })

# =========================
# GENERATE REPORT
# =========================

report_df = pd.DataFrame(report_data)

report_path = "outputs/email_report.csv"

report_df.to_csv(report_path, index=False)

print("\nAUTOMATION COMPLETED")
print(f"\nReport Generated: {report_path}")