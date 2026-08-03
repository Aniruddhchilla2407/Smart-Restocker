# api/routes/users.py

from fastapi import APIRouter, Depends
from api.middleware.auth import get_current_user_id
from storage.repository import get_pool

router = APIRouter()


@router.get("/me")
async def get_my_profile(user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT id, email, created_at FROM users WHERE id = $1", user_id)
    return dict(row)