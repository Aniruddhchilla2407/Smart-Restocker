# shared/utils.py

from datetime import datetime, timezone


def utc_now() -> datetime:
    """Single source of truth for 'now' across all services — avoids naive/aware datetime bugs."""
    return datetime.now(timezone.utc)


def percent_change(old_value: float, new_value: float) -> float:
    """Returns signed percent change. Negative = decrease."""
    if old_value == 0:
        return 0.0
    return round(((new_value - old_value) / old_value) * 100, 2)