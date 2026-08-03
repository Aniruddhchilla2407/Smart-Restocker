# shared/events.py

from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum
from typing import Optional


class EventType(str, Enum):
    PRICE_DROP = "price_drop"
    PRICE_INCREASE = "price_increase"
    RESTOCK = "restock"
    OUT_OF_STOCK = "out_of_stock"
    ANOMALY = "anomaly"


class BaseEvent(BaseModel):
    event_type: EventType
    product_id: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    source: str = "product_feed"  # useful later if you add real scrapers


class PriceDropEvent(BaseEvent):
    event_type: EventType = EventType.PRICE_DROP
    old_price: float
    new_price: float
    currency: str = "USD"
    percent_change: float  # negative for drops

    @property
    def drop_amount(self) -> float:
        return round(self.old_price - self.new_price, 2)


class PriceIncreaseEvent(BaseEvent):
    event_type: EventType = EventType.PRICE_INCREASE
    old_price: float
    new_price: float
    currency: str = "USD"
    percent_change: float


class RestockEvent(BaseEvent):
    event_type: EventType = EventType.RESTOCK
    previous_stock_status: str  # e.g. "out_of_stock"
    current_stock_status: str   # e.g. "in_stock"
    quantity_available: Optional[int] = None


class OutOfStockEvent(BaseEvent):
    event_type: EventType = EventType.OUT_OF_STOCK
    last_known_price: float


class AnomalyEvent(BaseEvent):
    event_type: EventType = EventType.ANOMALY
    reason: str              # e.g. "price_spike", "impossible_discount"
    raw_value: float
    expected_range_min: Optional[float] = None
    expected_range_max: Optional[float] = None