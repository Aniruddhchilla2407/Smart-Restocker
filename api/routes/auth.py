# api/routes/auth.py

from fastapi import APIRouter, HTTPException, status
import asyncpg

from api.schemas.auth import UserRegister, UserLogin, TokenResponse
from api.services.auth_service import hash_password, verify_password, create_access_token
from storage.repository import get_pool

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: UserRegister):
    pool = await get_pool()
    hashed = hash_password(payload.password)

    async with pool.acquire() as conn:
        try:
            row = await conn.fetchrow(
                "INSERT INTO users (email, hashed_password) VALUES ($1, $2) RETURNING id",
                payload.email, hashed,
            )
        except asyncpg.UniqueViolationError:
            raise HTTPException(status_code=400, detail="Email already registered")

    token = create_access_token(str(row["id"]))
    return TokenResponse(access_token=token)


@router.post("/login", response_model=TokenResponse)
async def login(payload: UserLogin):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT id, hashed_password FROM users WHERE email = $1", payload.email)

    if row is None or not verify_password(payload.password, row["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token(str(row["id"]))
    return TokenResponse(access_token=token)