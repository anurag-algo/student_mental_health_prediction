from fastapi import APIRouter

from app.ml.model_loader import is_model_loaded

router = APIRouter()


@router.get("/health")
def health_check():
    loaded = is_model_loaded()
    return {
        "status": "healthy" if loaded else "degraded",
        "model_loaded": loaded,
        "message": "Student Mental Health API is running",
    }
