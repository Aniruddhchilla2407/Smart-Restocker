# api/routes/notifications.py

from fastapi import APIRouter, Depends
from typing import List

from api.middleware.auth import get_current_user_id
from storage.repository import get_pool

router = APIRouter()


@router.get("/")
async def get_my_notifications(user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """SELECT * FROM notifications
               WHERE user_id = $1
               ORDER BY sent_at DESC
               LIMIT 50""",
            user_id,
        )
    return [dict(row) for row in rows]