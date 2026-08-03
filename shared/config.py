# shared/config.py

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/pricewatch"

    # Redis / event bus (used by scheduler, ingestion, notifications)
    REDIS_URL: str = "redis://localhost:6379/0"
    EVENT_STREAM_KEY: str = "pricewatch:events"

    # Product feed service
    PRODUCT_FEED_URL: str = "http://localhost:8001"

    # Scheduler
    DEFAULT_POLL_INTERVAL_SECONDS: int = 300

    # Notifications
    SMTP_HOST: str = "localhost"
    SMTP_PORT: int = 1025
    NOTIFICATION_FROM_EMAIL: str = "alerts@pricewatch.local"

    # Auth
    JWT_SECRET_KEY: str = "change-me-in-env"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60 * 24

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()