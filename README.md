# PriceWatch

A real-time price and stock tracking platform with ML-powered drop predictions. Add a product to track, and PriceWatch monitors its price and stock status, alerts you when it matters, and predicts whether a price drop is likely — so you know whether to buy now or wait.

Built as an open-source, event-driven system: a simulated real-time product feed, a validating data pipeline, a machine learning layer for price predictions, and a live dashboard — split across independently deployable services.

> **Status:** Actively in development. Backend, API, and frontend are functional end-to-end. Data engineering pipeline and ML models are in progress.

## Why "simulated" real-time data?

Rather than scraping live retailers (fragile, legally gray, and unreliable for demos), PriceWatch includes a **product feed simulator** that generates realistic pricing events — flash sales, restocks, seasonal discounts, and price anomalies — on a controllable schedule. This gives the data pipeline and ML models genuine real-time behavior to work with, without depending on external sites. The feed is built behind a clean interface, so a real scraper could be swapped in later without changing anything downstream.

## Architecture
User Layer (React Dashboard)
│
FastAPI Backend ──────────────┐
│ │
Scheduler ──▶ Product Feed Service (Simulator)
│
Data Engineering Pipeline (validate → normalize → dedupe → detect changes → emit events)
│
┌────┴────┐
TimescaleDB ML Layer (feature engineering → prediction models)
│
Notification Service (email/SMS/push, triggered by pipeline events)
Full diagram and component breakdown in [`docs/architecture.md`](docs/architecture.md).

## Tech stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI, JWT auth |
| Data pipeline | Python, Redis Streams |
| Database | PostgreSQL + TimescaleDB |
| ML | scikit-learn / pandas (feature engineering, drop prediction, anomaly detection) |
| Frontend | React (Vite), Tailwind CSS, Recharts |
| Infra | Docker, GitHub Actions CI |

## Project structure
pricewatch/
├── api/ # FastAPI backend — auth, REST routes
├── product_feed/ # Simulated real-time product feed
├── scheduler/ # Polling orchestration
├── ingestion/ # Data validation, normalization, event pipeline
├── storage/ # DB schema and data-access layer
├── ml/ # Feature engineering, prediction models
├── notifications/ # Event-driven alerts (email/SMS/push)
├── frontend/ # React dashboard
├── shared/ # Shared contracts (event schemas, config)
└── docs/ # Architecture and design docs
## Getting started

### Prerequisites
- Python 3.11+
- Node.js 20+
- Docker

### 1. Clone and set up environment
```bash
git clone <https://github.com/Aniruddhchilla2407/Smart-Restocker>
cd pricewatch
cp .env.example .env   # fill in your local values
```

### 2. Start the database
```bash
docker run -d --name pricewatch-db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=pricewatch \
  -p 5432:5432 \
  timescale/timescaledb:latest-pg16
```

Apply the schema:
```bash
docker exec -i pricewatch-db psql -U postgres -d pricewatch < storage/schema.sql
```

### 3. Install backend dependencies
```bash
python -m venv venv
source venv/bin/activate       # venv\Scripts\Activate.ps1 on Windows
pip install -r requirements.txt
pip install -r shared/requirements.txt
pip install -r storage/requirements.txt
pip install -r api/requirements.txt
```

### 4. Run the API
```bash
uvicorn api.main:app --reload --port 8000
```
Visit `http://localhost:8000/docs` for interactive API docs.

### 5. Run the frontend
```bash
cd frontend
npm install
npm run dev
```
Visit `http://localhost:5173`.

Full setup notes (including Redis, product feed, and ML services) in [`docs/setup.md`](docs/setup.md).

## Contributing

This is a two-person project split by area of ownership:
- **Backend, API, systems, frontend** — [Your Name](https://github.com/Aniruddhchilla2407)
- **Data engineering, ML** — [Friend's Name](https://github.com/her-username)

See [`docs/architecture.md`](docs/architecture.md) for the full component breakdown and [`shared/`](shared/) for the contracts both sides build against.

## License

MIT — see [LICENSE](LICENSE).