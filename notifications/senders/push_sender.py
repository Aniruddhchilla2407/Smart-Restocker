# notifications/senders/push_sender.py

from shared.logger import get_logger

logger = get_logger(__name__)


def send_push(user_id: str, message: str) -> None:
    """
    Stub — push notifications not implemented yet.
    Would integrate with FCM/APNs in the future.
    """
    logger.info(f"[STUB] Would send push to user {user_id}: {message}")