# api/routes/wishlist.py

from fastapi import APIRouter, HTTPException, Depends
from typing import List
import asyncpg

from api.schemas.products import ProductResponse
from api.schemas.wishlist import WishlistAdd
from api.middleware.auth import get_current_user_id
from storage.repository import get_pool

router = APIRouter()


@router.get("/", response_model=List[ProductResponse])
async def get_my_wishlist(user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT p.* FROM products p
               JOIN wishlist_items w ON w.product_id = p.id
               WHERE w.user_id = $1
               ORDER BY w.added_at DESC""",
            user_id,
        )
    return [ProductResponse(**dict(row)) for row in rows]


@router.post("/", status_code=201)
async def add_to_wishlist(payload: WishlistAdd, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        try:
            await conn.execute(
                "INSERT INTO wishlist_items (user_id, product_id) VALUES ($1, $2)",
                user_id, payload.product_id,
            )
        except asyncpg.UniqueViolationError:
            raise HTTPException(status_code=400, detail="Product already in wishlist")
        except asyncpg.ForeignKeyViolationError:
            raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Added to wishlist"}


@router.delete("/{product_id}", status_code=204)
async def remove_from_wishlist(product_id: str, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        result = await conn.execute(
            "DELETE FROM wishlist_items WHERE user_id = $1 AND product_id = $2",
            user_id, product_id,
        )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Item not in wishlist")