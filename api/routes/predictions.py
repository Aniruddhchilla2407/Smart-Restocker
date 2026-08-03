# api/routes/predictions.py

from fastapi import APIRouter, HTTPException
from storage.repository import get_pool

router = APIRouter()


@router.get("/{product_id}")
async def get_latest_prediction(product_id: str):
    """
    Reads the latest ML prediction for a product.
    ml/inference/inference_service.py writes to the `predictions` table;
    this route just reads the latest row. No ML logic lives here.
    """
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            """SELECT * FROM predictions
               WHERE product_id = $1
               ORDER BY generated_at DESC LIMIT 1""",
            product_id,
        )
    if row is None:
        raise HTTPException(status_code=404, detail="No prediction available yet")
    return dict(row)