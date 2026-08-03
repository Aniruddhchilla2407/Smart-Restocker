# scheduler/scheduler.py

import asyncio
from shared.logger import get_logger
from scheduler.config import POLL_INTERVAL_SECONDS
from scheduler.tasks import poll_all_active_products
from storage.repository import get_all_active_product_ids   # her/shared storage layer
from ingestion.pipeline import process_snapshot              # hands off to her pipeline

logger = get_logger(__name__)


async def run_polling_loop():
    """
    Main scheduler loop. Every POLL_INTERVAL_SECONDS:
    1. Get active product IDs from storage
    2. Poll product_feed for each
    3. Hand each raw snapshot to the ingestion pipeline
    """
    logger.info("Scheduler started.")
    while True:
        try:
            product_ids = await get_all_active_product_ids()
            logger.info(f"Polling {len(product_ids)} active products.")

            snapshots = await poll_all_active_products(product_ids)

            for snapshot in snapshots:
                await process_snapshot(snapshot)

            logger.info(f"Cycle complete. {len(snapshots)} snapshots processed.")

        except Exception as e:
            logger.error(f"Scheduler loop error: {e}", exc_info=True)

        await asyncio.sleep(POLL_INTERVAL_SECONDS)


if __name__ == "__main__":
    asyncio.run(run_polling_loop())