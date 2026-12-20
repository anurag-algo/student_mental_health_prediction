from typing import Literal

from pydantic import BaseModel, Field, field_validator


class PredictionRequest(BaseModel):
    age: int = Field(..., ge=15, le=35, description="Student age in years")
    gender: Literal["Female", "Male"]
    country: str = Field(..., min_length=2, max_length=60)
    academic_level: Literal["High School", "Undergraduate", "Graduate"]
    most_used_platform: Literal[
        "Facebook",
        "Instagram",
        "KakaoTalk",
        "LINE",
        "LinkedIn",
        "Snapchat",
        "TikTok",
        "Twitter",
        "VKontakte",
        "WeChat",
        "WhatsApp",
        "YouTube",
    ]
    purpose_of_use: Literal["Education", "Entertainment", "Networking", "News"]
    avg_daily_usage_hours: float = Field(
        ..., ge=0.0, le=24.0, description="Average daily social media usage in hours"
    )
    daily_unlocks: int = Field(
        ..., ge=0, le=1000, description="Number of phone unlocks per day"
    )
    study_hours: float = Field(
        ..., ge=0.0, le=24.0, description="Average daily study hours"
    )
    physical_activity_hours: float = Field(
        ..., ge=0.0, le=24.0, description="Average daily physical activity hours"
    )
    sleep_hours_per_night: float = Field(
        ..., ge=0.0, le=24.0, description="Average sleep duration per night in hours"
    )
    stress_level: Literal["Low", "Medium", "High", "Very High"]

    @field_validator("country")
    @classmethod
    def strip_country(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise ValueError("Country must be at least 2 characters.")
        return cleaned

    model_config = {
        "json_schema_extra": {
            "example": {
                "age": 21,
                "gender": "Male",
                "country": "India",
                "academic_level": "Undergraduate",
                "most_used_platform": "Instagram",
                "purpose_of_use": "Entertainment",
                "avg_daily_usage_hours": 4.2,
                "daily_unlocks": 140,
                "study_hours": 4.0,
                "physical_activity_hours": 2.0,
                "sleep_hours_per_night": 7.0,
                "stress_level": "Medium",
            }
        }
    }


class PredictionResponse(BaseModel):
    predicted_score: float = Field(..., ge=1.0, le=10.0)
    category: Literal["At Risk", "Moderate", "Good", "Excellent"]
    summary: str
    recommendations: list[str]
    grouped_country: str
    model_algorithm: str


class MetadataResponse(BaseModel):
    genders: list[str]
    countries: list[str]
    top_countries: list[str]
    academic_levels: list[str]
    platforms: list[str]
    purposes: list[str]
    stress_levels: list[str]
    model: dict[str, object]
