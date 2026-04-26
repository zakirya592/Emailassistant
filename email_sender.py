import smtplib
from email.mime.text import MIMEText
import config
from plyer import notification


def send_email(to_email, subject, body):
    if config.TEST_MODE:
        return
    body = body.strip() + "\n\nBest regards,\nMuhammad Zakirya"
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = config.EMAIL
    msg["To"] = to_email
    try:
        with smtplib.SMTP_SSL(config.SMTP_SERVER, config.SMTP_PORT) as server:
            server.login(config.EMAIL, config.APP_PASSWORD)
            server.send_message(msg)
        notification.notify(
            title="Email Assistant",
            message=f"Email sent to {to_email}",
            timeout=10
        )
    except Exception as e:
        notification.notify(
            title="Email Assistant",
            message=f"Failed to send email to {to_email}: {str(e)}",
            timeout=10
        )
