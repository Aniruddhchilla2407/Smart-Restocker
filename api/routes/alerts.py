# api/routes/alerts.py

from fastapi import APIRouter, HTTPException, Depends
from typing import List

from api.schemas.alerts import AlertCreate, AlertResponse
from api.middleware.auth import get_current_user_id
from storage.repository import get_pool

router = APIRouter()


@router.get("/", response_model=List[AlertResponse])
async def list_my_alerts(user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("SELECT * FROM alerts WHERE user_id = $1", user_id)
    return [AlertResponse(**dict(row)) for row in rows]


@router.post("/", response_model=AlertResponse, status_code=201)
async def create_alert(payload: AlertCreate, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            """INSERT INTO alerts (user_id, product_id, alert_type, target_price, percent_threshold)
               VALUES ($1, $2, $3, $4, $5) RETURNING *""",
            user_id, payload.product_id, payload.alert_type,
            payload.target_price, payload.percent_threshold,
        )
    return AlertResponse(**dict(row))


@router.delete("/{alert_id}", status_code=204)
async def delete_alert(alert_id: str, user_id: str = Depends(get_current_user_id)):
    pool = await get_pool()
    async with pool.acquire() as conn:
        result = await conn.execute(
            "DELETE FROM alerts WHERE id = $1 AND user_id = $2", alert_id, user_id
        )
    if result == "DELETE 0":
        raise HTTPException(status_code=404, detail="Alert not found")