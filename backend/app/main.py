from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
from app.config import settings


app = FastAPI(
    title="Car Wash Management Platform",
    description="AI-powered car wash management backend",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "project": "Car Wash Management Platform",
        "status": "running",
        "environment": settings.app_env
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/health/database")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )

from app.api.auth import router as auth_router

app.include_router(auth_router)
