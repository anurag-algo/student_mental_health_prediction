from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import health, prediction
from app.core.config import settings
from app.ml.model_loader import load_model

logging.basicConfig(level=getattr(logging, settings.log_level.upper(), logging.INFO))
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        load_model()
    except Exception as exc:
        logger.error("Failed to preload ML model on startup: %s", exc)
    yield


app = FastAPI(
    title=settings.app_name,
    description="API for predicting student mental health scores based on lifestyle and social media habits.",
    version=settings.app_version,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Student Mental Health Prediction API is running!",
        "version": settings.app_version,
        "docs": "/docs",
    }


app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(prediction.router, prefix="/api/v1", tags=["Prediction"])
