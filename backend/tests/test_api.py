from fastapi.testclient import TestClient

from app.main import app


def test_home():
    with TestClient(app) as client:
        response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert "Student Mental Health Prediction API" in body["message"]


def test_health_check():
    with TestClient(app) as client:
        response = client.get("/api/v1/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["model_loaded"] is True


def test_metadata():
    with TestClient(app) as client:
        response = client.get("/api/v1/metadata")
    assert response.status_code == 200
    body = response.json()
    assert "India" in body["countries"]
    assert "Low" in body["stress_levels"]
    assert body["model"]["algorithm"] == "Random Forest Regressor"


def test_predict_healthy_profile():
    payload = {
        "age": 23,
        "gender": "Female",
        "country": "India",
        "academic_level": "Graduate",
        "most_used_platform": "LinkedIn",
        "purpose_of_use": "Education",
        "avg_daily_usage_hours": 1.6,
        "daily_unlocks": 70,
        "study_hours": 7.0,
        "physical_activity_hours": 2.5,
        "sleep_hours_per_night": 8.5,
        "stress_level": "Low",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert 1.0 <= body["predicted_score"] <= 10.0
    assert body["predicted_score"] >= 6.5
    assert body["grouped_country"] == "India"
    assert len(body["recommendations"]) >= 1


def test_predict_at_risk_profile_and_country_grouping():
    payload = {
        "age": 19,
        "gender": "Male",
        "country": "Brazil",
        "academic_level": "Undergraduate",
        "most_used_platform": "TikTok",
        "purpose_of_use": "Entertainment",
        "avg_daily_usage_hours": 8.0,
        "daily_unlocks": 245,
        "study_hours": 1.0,
        "physical_activity_hours": 0.5,
        "sleep_hours_per_night": 4.8,
        "stress_level": "Very High",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert 1.0 <= body["predicted_score"] <= 10.0
    assert body["predicted_score"] <= 6.0
    assert body["grouped_country"] == "Other"
    assert len(body["recommendations"]) >= 3


def test_predict_validation_error():
    payload = {
        "age": 10,
        "gender": "Female",
        "country": "USA",
        "academic_level": "Undergraduate",
        "most_used_platform": "Instagram",
        "purpose_of_use": "Entertainment",
        "avg_daily_usage_hours": 30.0,
        "daily_unlocks": -5,
        "study_hours": 4.0,
        "physical_activity_hours": 1.0,
        "sleep_hours_per_night": 7.0,
        "stress_level": "Invalid",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/predict", json=payload)
    assert response.status_code == 422
