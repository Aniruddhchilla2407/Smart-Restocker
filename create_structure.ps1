# Root Project Folder
$root = "Smart-Restocker"

# Create Root
New-Item -ItemType Directory -Force -Path $root | Out-Null

# Folder Structure
$folders = @(
"api/routes",
"api/services",
"api/database",
"api/schemas",
"api/middleware",
"api/utils",

"product_feed/scenarios",

"scheduler",

"ingestion",

"storage/migrations",

"ml/data",
"ml/features",
"ml/models",
"ml/training",
"ml/inference",

"notifications/consumers",
"notifications/senders",
"notifications/templates",

"frontend/public",
"frontend/src/api",
"frontend/src/assets",
"frontend/src/components",
"frontend/src/pages",
"frontend/src/context",
"frontend/src/hooks",
"frontend/src/utils",

"shared",

"docs",

"tests/api",
"tests/product_feed",
"tests/ingestion",
"tests/storage",
"tests/ml",
"tests/notifications",
"tests/frontend",

"scripts",

".github/workflows",

"docker"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path "$root/$folder" | Out-Null
}

# Files
$files = @(
"api/routes/auth.py",
"api/routes/users.py",
"api/routes/products.py",
"api/routes/alerts.py",
"api/routes/predictions.py",
"api/routes/health.py",
"api/config.py",
"api/main.py",
"api/requirements.txt",

"product_feed/simulator.py",
"product_feed/product_catalog.py",
"product_feed/event_generator.py",
"product_feed/pricing_engine.py",
"product_feed/inventory_engine.py",
"product_feed/scenarios/flash_sale.py",
"product_feed/scenarios/seasonal_sale.py",
"product_feed/scenarios/restock.py",
"product_feed/scenarios/anomaly.py",
"product_feed/scenarios/price_fluctuation.py",
"product_feed/requirements.txt",

"scheduler/scheduler.py",
"scheduler/tasks.py",
"scheduler/config.py",
"scheduler/requirements.txt",

"ingestion/pipeline.py",
"ingestion/validator.py",
"ingestion/normalizer.py",
"ingestion/deduplicator.py",
"ingestion/change_detector.py",
"ingestion/event_producer.py",
"ingestion/requirements.txt",

"storage/schema.sql",
"storage/repository.py",
"storage/timeseries_queries.py",
"storage/seed_data.py",
"storage/requirements.txt",

"ml/data/dataset_builder.py",
"ml/data/feature_store.py",
"ml/features/feature_engineering.py",
"ml/models/price_drop_predictor.py",
"ml/models/buy_recommender.py",
"ml/models/anomaly_detector.py",
"ml/training/train.py",
"ml/training/evaluate.py",
"ml/training/save_model.py",
"ml/inference/inference_service.py",
"ml/requirements.txt",

"notifications/consumers/event_consumer.py",
"notifications/senders/email_sender.py",
"notifications/senders/sms_sender.py",
"notifications/senders/push_sender.py",
"notifications/config.py",
"notifications/requirements.txt",

"frontend/src/components/Navbar.jsx",
"frontend/src/components/ProductCard.jsx",
"frontend/src/components/PriceChart.jsx",
"frontend/src/components/AlertConfig.jsx",
"frontend/src/components/PredictionCard.jsx",
"frontend/src/components/NotificationHistory.jsx",

"frontend/src/pages/Dashboard.jsx",
"frontend/src/pages/Wishlist.jsx",
"frontend/src/pages/ProductDetails.jsx",
"frontend/src/pages/Analytics.jsx",
"frontend/src/pages/Admin.jsx",

"frontend/src/App.jsx",
"frontend/src/main.jsx",

"frontend/package.json",
"frontend/vite.config.js",

"shared/events.py",
"shared/config.py",
"shared/constants.py",
"shared/logger.py",
"shared/exceptions.py",
"shared/utils.py",

"docs/architecture.md",
"docs/api_design.md",
"docs/database_design.md",
"docs/ml_pipeline.md",
"docs/setup.md",
"docs/deployment.md",

"scripts/init_db.py",
"scripts/generate_sample_data.py",
"scripts/create_admin.py",

".github/workflows/backend-ci.yml",
".github/workflows/data-ml-ci.yml",
".github/workflows/frontend-ci.yml",

"docker/api.Dockerfile",
"docker/simulator.Dockerfile",
"docker/frontend.Dockerfile",
"docker/scheduler.Dockerfile",

"README.md",
".gitignore",
".env.example",
"docker-compose.yml",
"requirements.txt",
"LICENSE"
)

foreach ($file in $files) {
    New-Item -ItemType File -Force -Path "$root/$file" | Out-Null
}

Write-Host ""
Write-Host "✅ Smart-Restocker project structure created successfully!"