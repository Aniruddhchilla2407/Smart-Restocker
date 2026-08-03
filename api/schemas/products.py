# api/schemas/products.py

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ProductCreate(BaseModel):
    name: str
    url: Optional[str] = None
    category: Optional[str] = None


class ProductResponse(BaseModel):
    id: str
    name: str
    current_price: float
    currency: str
    current_stock_status: str
    quantity_available: Optional[int]
    last_checked_at: Optional[datetime]

    class Config:
        from_attributes = True