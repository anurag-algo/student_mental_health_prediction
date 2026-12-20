import logging

from fastapi import APIRouter, HTTPException, status

from app.ml.constants import (
    ACADEMIC_LEVELS,
    COUNTRIES,
    GENDERS,
    MODEL_METADATA,
    PLATFORMS,
    PURPOSES,
    STRESS_LEVELS,
    TOP_COUNTRIES,
)
from app.schemas.prediction import (
    MetadataResponse,
    PredictionRequest,
    PredictionResponse,
)
from app.services.prediction_service import predict_mental_health

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/metadata", response_model=MetadataResponse)
def get_metadata() -> MetadataResponse:
    return MetadataResponse(
        genders=list(GENDERS),
        countries=list(COUNTRIES),
        top_countries=list(TOP_COUNTRIES),
        academic_levels=list(ACADEMIC_LEVELS),
        platforms=list(PLATFORMS),
        purposes=list(PURPOSES),
        stress_levels=list(STRESS_LEVELS),
        model=MODEL_METADATA,
    )


@router.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest) -> PredictionResponse:
    try:
        return predict_mental_health(payload)
    except FileNotFoundError as exc:
        logger.error("Model unavailable: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Prediction model is currently unavailable.",
        ) from exc
    except Exception as exc:
        logger.exception("Prediction failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate prediction.",
        ) from exc
