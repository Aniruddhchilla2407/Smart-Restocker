# api/routes/health.py

from fastapi import APIRouter
from storage.repository import get_pool

router = APIRouter()


@router.get("/")
async def health_check():
    try:
        pool = await get_pool()
        async with pool.acquire() as conn:
            await conn.execute("SELECT 1")
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "degraded", "database": "unreachable", "error": str(e)}