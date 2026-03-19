# send_email.py

import smtplib
import uuid
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import SMTP_SERVER, SMTP_PORT, SENDER_EMAIL, SENDER_PASSWORD, TARGETS, TRACKING_BASE_URL

def send_phishing_email(target_name, target_email, token):
    tracking_url = f"{TRACKING_BASE_URL}/track/{token}"

    subject = "⚠️ Urgent: Your Account Password Will Expire"

    html_body = f"""
    <html><body>
    <p>Dear {target_name},</p>
    <p>Our system has detected that your account password is about to expire in <b>24 hours</b>.</p>
    <p>Please click the link below immediately to reset your password and avoid losing access:</p>
    <p><a href="{tracking_url}">👉 Reset My Password Now</a></p>
    <p>If you do not act, your account will be locked.</p>
    <br>
    <p>— IT Security Team</p>
    </body></html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = target_email
    msg.attach(MIMEText(html_body, "html"))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, target_email, msg.as_string())
            print(f"[✓] Email sent to {target_name} <{target_email}> | Token: {token}")
    except smtplib.SMTPAuthenticationError:
        print("[✗] Authentication failed. Check your email and App Password in config.py")
    except smtplib.SMTPException as e:
        print(f"[✗] Failed to send to {target_email}: {e}")

if __name__ == "__main__":
    os.makedirs("logs", exist_ok=True)
    for target in TARGETS:
        token = str(uuid.uuid4())
        with open("logs/tokens.csv", "a") as f:
            f.write(f"{token},{target['name']},{target['email']}\n")
        send_phishing_email(target["name"], target["email"], token)