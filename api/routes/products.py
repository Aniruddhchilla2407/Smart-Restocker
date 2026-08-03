# api/routes/products.py

from fastapi import APIRouter, HTTPException, Depends
from typing import List

from api.schemas.products import ProductCreate, ProductResponse
from api.middleware.auth import get_current_user_id
from storage.repository import get_pool

router = APIRouter()


def _to_response(row) -> ProductResponse:
    """Converts a DB row into ProductResponse, handling UUID -> str conversion."""
    data = dict(row)
    data["id"] = str(data["id"])
    return ProductResponse(**data)


@router.get("/", response_model=List[ProductResponse])
async def list_products(user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT * FROM products ORDER BY created_at DESC")
    return [_to_response(row) for row in rows]


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT * FROM products WHERE id = $1", product_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return _to_response(row)


@router.post("/", response_model=ProductResponse, status_code=201)
async def create_product(payload: ProductCreate, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            """INSERT INTO products (name, url, category, current_price, current_stock_status)
               VALUES ($1, $2, $3, 0, 'in_stock') RETURNING *""",
            payload.name, payload.url, payload.category,
        )
    return _to_response(row)


@router.get("/{product_id}/history")
async def get_product_price_history(product_id: str, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT time, price, stock_status FROM price_history
               WHERE product_id = $1
               ORDER BY time ASC""",
            product_id,
        )
    return [dict(row) for row in rows]