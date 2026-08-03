# storage/repository.py

import asyncpg
from typing import Optional
from shared.config import settings
from shared.logger import get_logger
from shared.schemas import ProductSnapshot

logger = get_logger(__name__)

_pool: Optional[asyncpg.Pool] = None


async def get_pool() -> asyncpg.Pool:
    """Lazy-initialized connection pool, shared across the app lifetime."""
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(dsn=settings.DATABASE_URL, min_size=2, max_size=10)
        logger.info("Database connection pool created.")
    return _pool


async def close_pool():
    global _pool
    if _pool is not None:
        await _pool.close()
        _pool = None


# =========================================
# PRODUCTS
# =========================================

async def get_all_active_product_ids() -> list[str]:
    """
    Used by scheduler to know which products to poll each cycle.
    'Active' = has at least one active alert OR is on someone's wishlist.
    """
    pool = await get_pool()
    query = """
        SELECT DISTINCT p.id
        FROM products p
        LEFT JOIN alerts a ON a.product_id = p.id AND a.is_active = true
        LEFT JOIN wishlist_items w ON w.product_id = p.id
        WHERE a.id IS NOT NULL OR w.id IS NOT NULL
    """
    async with pool.acquire() as conn:
        rows = await conn.fetch(query)
        return [str(row["id"]) for row in rows]


async def get_product_by_id(product_id: str) -> Optional[asyncpg.Record]:
    pool = await get_pool()
    async with pool.acquire() as conn:
        return await conn.fetchrow("SELECT * FROM products WHERE id = $1", product_id)


async def update_product_current_state(snapshot: ProductSnapshot) -> None:
    """
    Updates the fast-read fields on `products`.
    Called alongside insert_price_history — see note on atomicity below.
    """
    pool = await get_pool()
    query = """
        UPDATE products
        SET current_price = $1,
            currency = $2,
            current_stock_status = $3,
            quantity_available = $4,
            last_checked_at = $5,
            updated_at = now()
        WHERE id = $6
    """
    async with pool.acquire() as conn:
        await conn.execute(
            query,
            snapshot.price,
            snapshot.currency,
            snapshot.stock_status.value,
            snapshot.quantity_available,
            snapshot.timestamp,
            snapshot.product_id,
        )


# =========================================
# PRICE HISTORY
# =========================================

async def insert_price_history(snapshot: ProductSnapshot) -> None:
    pool = await get_pool()
    query = """
        INSERT INTO price_history (time, product_id, price, currency, stock_status, quantity_available)
        VALUES ($1, $2, $3, $4, $5, $6)
    """
    async with pool.acquire() as conn:
        await conn.execute(
            query,
            snapshot.timestamp,
            snapshot.product_id,
            snapshot.price,
            snapshot.currency,
            snapshot.stock_status.value,
            snapshot.quantity_available,
        )


async def record_snapshot(snapshot: ProductSnapshot) -> None:
    """
    Convenience function for ingestion: writes to both price_history
    and products in a single transaction, so they never go out of sync
    (this is the atomicity note from the schema step).
    """
    pool = await get_pool()
    async with pool.acquire() as conn:
        async with conn.transaction():
            await conn.execute(
                """INSERT INTO price_history (time, product_id, price, currency, stock_status, quantity_available)
                   VALUES ($1, $2, $3, $4, $5, $6)""",
                snapshot.timestamp, snapshot.product_id, snapshot.price,
                snapshot.currency, snapshot.stock_status.value, snapshot.quantity_available,
            )
            await conn.execute(
                """UPDATE products
                   SET current_price = $1, currency = $2, current_stock_status = $3,
                       quantity_available = $4, last_checked_at = $5, updated_at = now()
                   WHERE id = $6""",
                snapshot.price, snapshot.currency, snapshot.stock_status.value,
                snapshot.quantity_available, snapshot.timestamp, snapshot.product_id,
            )


async def get_latest_price(product_id: str) -> Optional[asyncpg.Record]:
    """Used by ingestion's change_detector to compare new snapshot vs last known price."""
    pool = await get_pool()
    query = """
        SELECT * FROM price_history
        WHERE product_id = $1
        ORDER BY time DESC
        LIMIT 1
    """
    async with pool.acquire() as conn:
        return await conn.fetchrow(query, product_id)