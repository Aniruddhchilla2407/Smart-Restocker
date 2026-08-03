# Setup Guide

Detailed local development setup for all PriceWatch services. See the main [README](../README.md) for a quick start — this doc covers every service, including ones still in development.

## Prerequisites

- Python 3.11+
- Node.js 20+
- Docker Desktop
- Git

## 1. Clone and configure environment

```bash
git clone <repo-url>
cd pricewatch
cp .env.example .env
```

Open `.env` and fill in real local values. At minimum:
- `DATABASE_URL` — must match whatever Postgres container/port you run (see below)
- `JWT_SECRET_KEY` — generate one with:
```bash
  python -c "import secrets; print(secrets.token_hex(32))"
```

**Never commit `.env`.** Only `.env.example` (with placeholder values) belongs in the repo.

## 2. Database — PostgreSQL + TimescaleDB

Run via Docker:
```bash
docker run -d --name pricewatch-db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=pricewatch \
  -p 5432:5432 \
  timescale/timescaledb:latest-pg16
```

> If port `5432` is already in use on your machine (e.g. a local Postgres install), map to a different host port instead, e.g. `-p 5434:5432`, and update `DATABASE_URL` in `.env` to match (`localhost:5434`).

Apply the schema:
```bash
# macOS/Linux/Git Bash
docker exec -i pricewatch-db psql -U postgres -d pricewatch < storage/schema.sql

# Windows PowerShell
Get-Content storage/schema.sql | docker exec -i pricewatch-db psql -U postgres -d pricewatch
```

Verify tables were created:
```bash
docker exec -it pricewatch-db psql -U postgres -d pricewatch -c "\dt"
```

## 3. Redis (event bus)

Used by the ingestion pipeline (to publish events) and the notification service (to consume them).

```bash
docker run -d --name pricewatch-redis -p 6379:6379 redis:7-alpine
```

Confirm `REDIS_URL` in `.env` matches (`redis://localhost:6379/0` by default).

## 4. Backend API

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\Activate.ps1

pip install -r requirements.txt
pip install -r shared/requirements.txt
pip install -r storage/requirements.txt
pip install -r api/requirements.txt

uvicorn api.main:app --reload --port 8000
```

Check `http://localhost:8000/health` — should return:
```json
{"status": "ok", "database": "connected"}
```

Interactive API docs: `http://localhost:8000/docs`

### Create an account
Via `/docs` → `POST /auth/register`, or:
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "you@example.com", "password": "yourpassword"}'
```

### Grant yourself admin access (optional, for `/admin` dashboard)
```bash
docker exec -it pricewatch-db psql -U postgres -d pricewatch \
  -c "UPDATE users SET is_admin = true WHERE email = 'you@example.com';"
```

## 5. Frontend

```bash
cd frontend
npm install
npm run dev
```

Visit `http://localhost:5173`. Requests to `/api/*` are proxied to the backend at `localhost:8000` (see `frontend/vite.config.js`).

## 6. Scheduler

Polls active products on an interval and hands snapshots to the ingestion pipeline.

```bash
python -m scheduler.scheduler
```

> Requires `product_feed` (below) to be running, since it's what the scheduler polls.

## 7. Product Feed Simulator *(in progress)*

Generates realistic price/stock events (flash sales, restocks, anomalies) that the scheduler polls.

```bash
pip install -r product_feed/requirements.txt
uvicorn product_feed.main:app --reload --port 8001
```

Exposes `GET /products/{product_id}/snapshot` — shape defined in `shared/schemas.py` (`ProductSnapshot`). See [`docs/api_design.md`](api_design.md) for the full contract.

## 8. Ingestion Pipeline *(in progress)*

Validates and normalizes snapshots from the scheduler, writes to storage via `storage.repository.record_snapshot()`, and publishes events to Redis for the notification service.

```bash
pip install -r ingestion/requirements.txt
```

Entry point: `ingestion.pipeline.process_snapshot()`.

## 9. ML Service *(in progress)*

Feature engineering and prediction models (price-drop probability, anomaly detection). Reads historical data from `price_history`, writes predictions to the `predictions` table.

```bash
pip install -r ml/requirements.txt
python -m ml.training.train      # trains models on historical data
python -m ml.inference.inference_service   # runs inference, populates predictions table
```

## 10. Notification Service

Listens for events on Redis and sends alerts (email via SMTP, SMS/push are stubbed).

```bash
pip install -r notifications/requirements.txt
python -m notifications.consumers.event_consumer
```

For local email testing without a real SMTP provider, run [Mailpit](https://github.com/axllent/mailpit):
```bash
docker run -d --name pricewatch-mailpit -p 1025:1025 -p 8025:8025 axllent/mailpit
```
View sent emails at `http://localhost:8025`. Set `SMTP_HOST=localhost` and `SMTP_PORT=1025` in `.env`.

## Common issues

**`asyncpg` fails to build a wheel** — drop the version pin and let pip pick a compatible build: `pip install asyncpg`

**`bcrypt`/`passlib` crash on registration** (`AttributeError: module 'bcrypt' has no attribute '__about__'`) — newer `bcrypt` (4.x/5.x) isn't compatible with `passlib==1.7.4`. Pin `bcrypt==4.0.1`.

**Docker port conflicts on 5432** — check for a local Postgres install with `netstat -ano | findstr :5432` (Windows) and either stop it or map Docker to a different port.

**Docker credential store error** (`docker-credential-desktop not found`) — remove the `"credsStore"` line from `~/.docker/config.json`, fully restart Docker Desktop.

**`ModuleNotFoundError: email_validator`** — `pydantic`'s `EmailStr` needs it as a separate package: `pip install email-validator`