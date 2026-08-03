# notifications/config.py

from shared.config import settings

SMTP_HOST = settings.SMTP_HOST
SMTP_PORT = settings.SMTP_PORT
NOTIFICATION_FROM_EMAIL = settings.NOTIFICATION_FROM_EMAIL
REDIS_URL = settings.REDIS_URL
EVENT_STREAM_KEY = settings.EVENT_STREAM_KEY