from typing import Literal

import pandas as pd

from app.ml.constants import (
    FEATURE_COLUMNS,
    MODEL_METADATA,
    group_country,
)
from app.ml.model_loader import get_model
from app.schemas.prediction import PredictionRequest, PredictionResponse

Category = Literal["At Risk", "Moderate", "Good", "Excellent"]


def categorize_score(score: float) -> tuple[Category, str]:
    if score < 5.0:
        return (
            "At Risk",
            "Predicted mental health score is low. High digital load or low recovery habits may be weighing on well-being.",
        )
    if score < 6.5:
        return (
            "Moderate",
            "Predicted mental health score is in the moderate range. Small adjustments to screen time, sleep, or stress can help.",
        )
    if score < 8.0:
        return (
            "Good",
            "Predicted mental health score is healthy and balanced relative to the training cohort.",
        )
    return (
        "Excellent",
        "Predicted mental health score is strong, reflecting supportive daily routines and low stress.",
    )


def build_recommendations(payload: PredictionRequest) -> list[str]:
    tips: list[str] = []

    if payload.avg_daily_usage_hours >= 6.0:
        tips.append(
            "Consider setting app time limits to bring daily social media usage below 4 hours."
        )
    elif payload.avg_daily_usage_hours >= 4.0:
        tips.append(
            "Try scheduling focused screen-free blocks during study and evening wind-down hours."
        )

    if payload.daily_unlocks >= 180:
        tips.append(
            "Reduce non-essential notifications or enable Focus Mode to cut down frequent phone checks."
        )

    if payload.sleep_hours_per_night < 6.5:
        tips.append(
            "Aim for 7–8 hours of sleep per night and avoid screens 30 minutes before bed."
        )

    if payload.physical_activity_hours < 1.0:
        tips.append(
            "Adding 30–60 minutes of light daily movement such as walking or stretching can support mood and focus."
        )

    if payload.stress_level in {"High", "Very High"}:
        tips.append(
            "Prioritize short breaks, breathing exercises, or talking with a trusted friend or counselor during high-stress periods."
        )

    if not tips:
        tips.append(
            "Maintain your current balance of sleep, physical activity, study time, and mindful screen habits."
        )

    return tips


def predict_mental_health(payload: PredictionRequest) -> PredictionResponse:
    grouped = group_country(payload.country)

    row = {
        "Study_Hours": float(payload.study_hours),
        "Age": int(payload.age),
        "Avg_Daily_Usage_Hours": float(payload.avg_daily_usage_hours),
        "Daily_Unlocks": int(payload.daily_unlocks),
        "Physical_Activity_Hours": max(0.0, float(payload.physical_activity_hours)),
        "Sleep_Hours_Per_Night": float(payload.sleep_hours_per_night),
        "Gender": payload.gender,
        "Country": payload.country,
        "Academic_Level": payload.academic_level,
        "Most_Used_Platform": payload.most_used_platform,
        "Purpose_Of_Use": payload.purpose_of_use,
        "Grouped_country": grouped,
        "Stress_Level": payload.stress_level,
    }

    input_df = pd.DataFrame([row], columns=list(FEATURE_COLUMNS))
    model = get_model()
    raw_score = float(model.predict(input_df)[0])
    score = round(min(10.0, max(1.0, raw_score)), 2)

    category, summary = categorize_score(score)
    recommendations = build_recommendations(payload)

    return PredictionResponse(
        predicted_score=score,
        category=category,
        summary=summary,
        recommendations=recommendations,
        grouped_country=grouped,
        model_algorithm=str(MODEL_METADATA["algorithm"]),
    )
