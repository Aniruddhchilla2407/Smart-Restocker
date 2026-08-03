# api/schemas/alerts.py

from pydantic import BaseModel
from typing import Optional


class AlertCreate(BaseModel):
    product_id: str
    alert_type: str  # "target_price" | "any_drop" | "percent_drop" | "restock"
    target_price: Optional[float] = None
    percent_threshold: Optional[float] = None


class AlertResponse(BaseModel):
    id: str
    product_id: str
    alert_type: str
    target_price: Optional[float]
    percent_threshold: Optional[float]
    is_active: bool

    class Config:
        from_attributes = True