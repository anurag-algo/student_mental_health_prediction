import logging
from pathlib import Path
from typing import Any

import joblib

from app.core.config import settings

logger = logging.getLogger(__name__)

_model: Any | None = None


def load_model(model_path: Path | None = None) -> Any:
    """Load the trained ML pipeline once and cache it in memory."""
    global _model

    if _model is not None and model_path is None:
        return _model

    path = model_path or settings.model_path
    if not path.exists():
        raise FileNotFoundError(f"Model file not found at: {path}")

    loaded = joblib.load(path)
    if model_path is None:
        _model = loaded

    logger.info("ML model loaded successfully from %s", path)
    return loaded


def get_model() -> Any:
    """Return the cached ML model, loading it lazily if needed."""
    if _model is None:
        return load_model()
    return _model


def is_model_loaded() -> bool:
    return _model is not None
