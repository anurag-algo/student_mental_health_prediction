from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def _parse_cors_origins(raw: str) -> list[str]:
    return [origin.strip() for origin in raw.split(",") if origin.strip()]


def _resolve_model_path(raw: str) -> Path:
    path = Path(raw)
    if path.is_absolute():
        return path
    return BASE_DIR / path


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Student Mental Health Prediction API")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    app_env: str = os.getenv("APP_ENV", "development")
    model_path: Path = _resolve_model_path(
        os.getenv("MODEL_PATH", "models/Mental_Health_Model.pkl")
    )
    cors_origins: tuple[str, ...] = tuple(
        _parse_cors_origins(
            os.getenv(
                "CORS_ORIGINS",
                "http://localhost:5173,http://127.0.0.1:5173,http://localhost:3000",
            )
        )
    )
    log_level: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
