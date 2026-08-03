# notifications/senders/email_sender.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from notifications.config import SMTP_HOST, SMTP_PORT, NOTIFICATION_FROM_EMAIL
from shared.logger import get_logger
from shared.exceptions import NotificationDeliveryError

logger = get_logger(__name__)


def send_email(to_email: str, subject: str, body: str) -> None:
    msg = MIMEMultipart()
    msg["From"] = NOTIFICATION_FROM_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.send_message(msg)
        logger.info(f"Email sent to {to_email}: {subject}")
    except Exception as e:
        logger.error(f"Failed to send email to {to_email}: {e}")
        raise NotificationDeliveryError(f"Email delivery failed: {e}") from e