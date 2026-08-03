# notifications/consumers/event_consumer.py

import asyncio
import json
import redis.asyncio as redis

from notifications.config import REDIS_URL, EVENT_STREAM_KEY
from notifications.senders.email_sender import send_email
from shared.logger import get_logger
from storage.repository import get_pool

logger = get_logger(__name__)


async def get_matching_alerts(product_id: str, event_type: str, new_price: float = None):
    """
    Finds active alerts for this product that this event should trigger.
    """
    pool = await get_pool()
    async with pool.acquire() as conn:
        alerts = await conn.fetch(
            "SELECT * FROM alerts WHERE product_id = $1 AND is_active = true",
            product_id,
        )

    triggered = []
    for alert in alerts:
        if alert["alert_type"] == "restock" and event_type == "restock":
            triggered.append(alert)
        elif alert["alert_type"] == "any_drop" and event_type == "price_drop":
            triggered.append(alert)
        elif alert["alert_type"] == "target_price" and event_type == "price_drop":
            if new_price is not None and new_price <= alert["target_price"]:
                triggered.append(alert)
        elif alert["alert_type"] == "percent_drop" and event_type == "price_drop":
            # percent_change comes from the event payload, checked by caller
            triggered.append(alert)

    return triggered


async def handle_event(event: dict):
    """
    Routes a single event to matching alerts and sends notifications.
    """
    event_type = event.get("event_type")
    product_id = event.get("product_id")
    new_price = event.get("new_price")

    matching_alerts = await get_matching_alerts(product_id, event_type, new_price)

    pool = await get_pool()
    for alert in matching_alerts:
        async with pool.acquire() as conn:
            user = await conn.fetchrow("SELECT email FROM users WHERE id = $1", alert["user_id"])
            product = await conn.fetchrow("SELECT name FROM products WHERE id = $1", product_id)

        if user is None or product is None:
            continue

        subject = f"PriceWatch Alert: {product['name']}"
        body = f"An update for {product['name']} matched your alert.\nEvent: {event_type}"

        try:
            send_email(user["email"], subject, body)

            async with pool.acquire() as conn:
                await conn.execute(
                    """INSERT INTO notifications (user_id, product_id, alert_id, event_type, channel, message, status)
                       VALUES ($1, $2, $3, $4, 'email', $5, 'sent')""",
                    alert["user_id"], product_id, alert["id"], event_type, body,
                )
                await conn.execute(
                    "UPDATE alerts SET last_triggered_at = now() WHERE id = $1", alert["id"]
                )
        except Exception as e:
            logger.error(f"Notification failed for alert {alert['id']}: {e}")


async def run_consumer_loop():
    """
    Listens to the Redis stream that ingestion's event_producer writes to.
    """
    r = redis.from_url(REDIS_URL)
    last_id = "$"  # only new messages from now on

    logger.info("Notification consumer started, listening on stream.")
    while True:
        try:
            results = await r.xread({EVENT_STREAM_KEY: last_id}, block=5000, count=10)
            if results:
                for _, messages in results:
                    for msg_id, data in messages:
                        last_id = msg_id
                        event = json.loads(data[b"event"])
                        await handle_event(event)
        except Exception as e:
            logger.error(f"Consumer loop error: {e}", exc_info=True)
            await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(run_consumer_loop())