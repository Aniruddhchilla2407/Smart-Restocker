# shared/schemas.py
"""
Shared data contracts between services.
Both product_feed (producer) and scheduler/ingestion (consumers)
import THIS file — never redefine this shape independently.
"""

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from shared.constants import StockStatus


class ProductSnapshot(BaseModel):
    """
    The exact shape returned by:
    GET /products/{product_id}/snapshot  (product_feed service)

    and consumed by:
    scheduler/tasks.py -> ingestion/pipeline.py
    """
    product_id: str
    price: float
    currency: str = "USD"
    stock_status: StockStatus
    quantity_available: Optional[int] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)