# scheduler/tasks.py

import httpx
from shared.logger import get_logger
from shared.exceptions import FeedUnavailableError
from scheduler.config import PRODUCT_FEED_URL

logger = get_logger(__name__)


async def fetch_product_update(product_id: str) -> dict:
    """
    Calls the product_feed simulator for the latest price/stock snapshot
    of a single product. Raw response — no validation here, that's ingestion's job.
    """
    url = f"{PRODUCT_FEED_URL}/products/{product_id}/snapshot"

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"Failed to fetch update for product {product_id}: {e}")
            raise FeedUnavailableError(f"product_feed unreachable for {product_id}") from e


async def poll_all_active_products(product_ids: list[str]) -> list[dict]:
    """
    Polls all given product IDs concurrently. Returns raw snapshots.
    Failures for individual products are logged and skipped, not fatal to the batch.
    """
    results = []
    for product_id in product_ids:
        try:
            snapshot = await fetch_product_update(product_id)
            results.append(snapshot)
        except FeedUnavailableError:
            continue  # already logged; move on to next product
    return results
# scheduler/tasks.py (updated fetch_product_update)

from shared.schemas import ProductSnapshot

async def fetch_product_update(product_id: str) -> ProductSnapshot:
    url = f"{PRODUCT_FEED_URL}/products/{product_id}/snapshot"

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            response = await client.get(url)
            response.raise_for_status()
            return ProductSnapshot(**response.json())  # validates shape here
        except httpx.HTTPError as e:
            logger.error(f"Failed to fetch update for product {product_id}: {e}")
            raise FeedUnavailableError(f"product_feed unreachable for {product_id}") from e