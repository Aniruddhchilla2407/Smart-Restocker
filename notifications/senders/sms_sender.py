# notifications/senders/sms_sender.py

from shared.logger import get_logger

logger = get_logger(__name__)


def send_sms(to_phone: str, message: str) -> None:
    """
    Stub — SMS delivery not implemented yet.
    Would integrate with Twilio or similar in the future.
    """
    logger.info(f"[STUB] Would send SMS to {to_phone}: {message}")