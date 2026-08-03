# api/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import auth, users, products, alerts, predictions, health, wishlist, notifications
from storage.repository import get_pool, close_pool
from shared.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(title="PriceWatch API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite dev server default
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    await get_pool()
    logger.info("API startup complete, DB pool ready.")


@app.on_event("shutdown")
async def shutdown():
    await close_pool()
    logger.info("API shutdown, DB pool closed.")


app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(products.router, prefix="/products", tags=["products"])
app.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
app.include_router(predictions.router, prefix="/predictions", tags=["predictions"])
app.include_router(wishlist.router, prefix="/wishlist", tags=["wishlist"])
app.include_router(notifications.router, prefix="/notifications", tags=["notifications"])