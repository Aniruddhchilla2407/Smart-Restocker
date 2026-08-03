# shared/constants.py

from enum import Enum


class StockStatus(str, Enum):
    IN_STOCK = "in_stock"
    OUT_OF_STOCK = "out_of_stock"


class AlertType(str, Enum):
    TARGET_PRICE = "target_price"
    ANY_DROP = "any_drop"
    PERCENT_DROP = "percent_drop"
    RESTOCK = "restock"


class Recommendation(str, Enum):
    BUY_NOW = "buy_now"
    WAIT = "wait"
    LIKELY_DROP = "likely_drop"


class NotificationChannel(str, Enum):
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"


# Polling defaults (scheduler)
DEFAULT_POLL_INTERVAL_SECONDS = 300      # 5 min baseline
MIN_POLL_INTERVAL_SECONDS = 60           # never poll faster than this
MAX_POLL_INTERVAL_SECONDS = 3600         # backoff ceiling for inactive products

# Anomaly detection thresholds (used by ingestion, referenced here so both sides agree)
MAX_REASONABLE_PRICE_DROP_PERCENT = 90   # >90% drop is almost certainly a data error