## Product Feed Snapshot Endpoint

**GET** `/products/{product_id}/snapshot`

Returns the current price/stock state for a single product.
This is the contract between `product_feed` (producer) and `scheduler` (consumer).
Shape is defined in `shared/schemas.py` as `ProductSnapshot` — import from there,
do not redefine.

### Response 200

| Field                | Type              | Notes                                  |
|----------------------|-------------------|-----------------------------------------|
| product_id           | string            | matches `products.id` in DB            |
| price                | float             |                                         |
| currency             | string            | default "USD"                          |
| stock_status         | "in_stock" \| "out_of_stock" |                              |
| quantity_available   | int or null       | nullable                               |
| timestamp            | ISO 8601 datetime | UTC                                     |

### Example

\```json
{
  "product_id": "b3f1c2e0-...",
  "price": 499.99,
  "currency": "USD",
  "stock_status": "in_stock",
  "quantity_available": 12,
  "timestamp": "2026-07-27T10:15:00Z"
}
\```