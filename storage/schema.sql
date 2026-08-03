-- storage/schema.sql

-- Enable TimescaleDB extension
CREATE EXTENSION IF NOT EXISTS timescaledb;

-- =========================================
-- USERS
-- =========================================
-- =========================================
-- USERS
-- =========================================
CREATE TABLE users (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email           VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    is_admin        BOOLEAN NOT NULL DEFAULT false,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);


-- =========================================
-- PRODUCTS
-- Stores CURRENT state (fast reads for dashboard)
-- =========================================
CREATE TABLE products (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name                VARCHAR(500) NOT NULL,
    url                 TEXT,                          -- nullable: simulator products may not have a real URL
    source              VARCHAR(50) NOT NULL DEFAULT 'product_feed',
    category            VARCHAR(100),

    current_price       NUMERIC(10, 2) NOT NULL,
    currency            VARCHAR(10) NOT NULL DEFAULT 'USD',
    current_stock_status VARCHAR(20) NOT NULL DEFAULT 'in_stock',  -- in_stock | out_of_stock
    quantity_available  INTEGER,

    last_checked_at     TIMESTAMPTZ,                   -- last time scheduler polled this product
    created_at          TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at          TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_source ON products(source);

-- =========================================
-- PRICE_HISTORY
-- Time-series table (TimescaleDB hypertable)
-- Full history for charts + ML training
-- =========================================
CREATE TABLE price_history (
    time            TIMESTAMPTZ NOT NULL,
    product_id      UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    price           NUMERIC(10, 2) NOT NULL,
    currency        VARCHAR(10) NOT NULL DEFAULT 'USD',
    stock_status    VARCHAR(20) NOT NULL,
    quantity_available INTEGER
);

-- Convert to hypertable, partitioned by time
SELECT create_hypertable('price_history', 'time');

CREATE INDEX idx_price_history_product_time ON price_history(product_id, time DESC);

-- =========================================
-- WISHLIST (user <-> product, many-to-many)
-- =========================================
CREATE TABLE wishlist_items (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    product_id      UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    added_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (user_id, product_id)
);

-- =========================================
-- ALERTS
-- User-configured thresholds per product
-- =========================================
CREATE TABLE alerts (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id             UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    product_id          UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,

    alert_type          VARCHAR(30) NOT NULL,      -- target_price | any_drop | percent_drop | restock
    target_price        NUMERIC(10, 2),             -- used if alert_type = target_price
    percent_threshold   NUMERIC(5, 2),              -- used if alert_type = percent_drop

    is_active           BOOLEAN NOT NULL DEFAULT true,
    last_triggered_at    TIMESTAMPTZ,
    created_at           TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_alerts_product ON alerts(product_id) WHERE is_active = true;

-- =========================================
-- PREDICTIONS
-- ML model outputs, one row per product per inference run
-- =========================================
CREATE TABLE predictions (
    id                      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id              UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,

    drop_probability        NUMERIC(5, 4),          -- 0.0000 - 1.0000
    recommendation           VARCHAR(20),             -- "buy_now" | "wait" | "likely_drop"
    predicted_drop_window_days INTEGER,               -- e.g. "likely to drop in next N days"

    model_version            VARCHAR(50),
    generated_at              TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_predictions_product_latest ON predictions(product_id, generated_at DESC);

-- =========================================
-- NOTIFICATIONS
-- Log of every alert actually sent (for NotificationHistory UI + admin dashboard)
-- =========================================
CREATE TABLE notifications (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    product_id      UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    alert_id        UUID REFERENCES alerts(id) ON DELETE SET NULL,

    event_type      VARCHAR(30) NOT NULL,      -- matches shared/events.py EventType
    channel         VARCHAR(20) NOT NULL,      -- email | sms | push
    message         TEXT,
    status          VARCHAR(20) NOT NULL DEFAULT 'sent',  -- sent | failed

    sent_at         TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_notifications_user ON notifications(user_id, sent_at DESC);

-- =========================================
-- ANOMALIES LOG
-- Filtered-out bad data points, kept for debugging/admin dashboard
-- (NOT used for notifications or ML training)
-- =========================================
CREATE TABLE anomalies (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id      UUID NOT NULL REFERENCES products(id) ON DELETE CASCADE,
    reason          VARCHAR(100) NOT NULL,
    raw_value       NUMERIC(10, 2),
    expected_min    NUMERIC(10, 2),
    expected_max    NUMERIC(10, 2),
    detected_at     TIMESTAMPTZ NOT NULL DEFAULT now()
);