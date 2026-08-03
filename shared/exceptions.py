# shared/exceptions.py

class PriceWatchException(Exception):
    """Base exception for all PriceWatch services."""
    pass


class ValidationError(PriceWatchException):
    """Raised when incoming data fails validation (ingestion)."""
    pass


class ProductNotFoundError(PriceWatchException):
    """Raised when a product_id doesn't exist."""
    pass


class SchedulerError(PriceWatchException):
    """Raised for scheduling/job-queue failures."""
    pass


class FeedUnavailableError(PriceWatchException):
    """Raised when product_feed doesn't respond or returns malformed data."""
    pass


class NotificationDeliveryError(PriceWatchException):
    """Raised when an email/sms/push send fails."""
    pass