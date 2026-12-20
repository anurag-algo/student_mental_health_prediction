# Student Mental Health Predictor

Full-stack web application that predicts a student's mental health score (1–10 scale) from social media usage, phone habits, sleep, physical activity, study hours, and stress level using a trained scikit-learn Random Forest pipeline.

**Live Demo:** https://student-mental-health-prediction-mu.vercel.app/

> Disclaimer: Predictions are educational estimates based on historical survey data and are not a medical diagnosis.

## Project Structure

- `backend/` — FastAPI service, Pydantic schemas, ML loader/prediction service, pytest suite, and Dockerfile.
- `frontend/` — React + Vite application, responsive UI, API client, nginx config, and Dockerfile.
- `dataset/` — Training CSV dataset (`Student Social Media And Mental Health Impact.csv`).
- `notebook/` — Model exploration and training notebook (`model_training.ipynb`).
- `docker-compose.yml` — Multi-container local setup (`backend` + `frontend`).
- `.github/workflows/ci.yml` — GitHub Actions CI for pytest, Vite build, and Docker Compose build.
- `render.yaml` & `frontend/vercel.json` — Deployment configurations.

## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | API status and docs link |
| `GET` | `/api/v1/health` | Health status and `model_loaded` flag |
| `GET` | `/api/v1/metadata` | Dropdown options and model evaluation metrics |
| `POST` | `/api/v1/predict` | Returns predicted score, category, summary, and tips |

Interactive OpenAPI docs are available at `/docs` when the backend is running.

## Local Development

### Backend

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

> Note: `scikit-learn==1.9.0` is pinned to match the serialized `backend/models/Mental_Health_Model.pkl`.

Run backend tests:

```bash
cd backend
pytest -v
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. Vite proxies `/api` requests to `http://127.0.0.1:8000`.

## Run with Docker Compose

```bash
docker compose up --build
```

- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`

## Environment Variables

### Backend (`backend/.env.example`)

- `APP_NAME` — API title
- `APP_VERSION` — API version
- `APP_ENV` — Environment label (`development` / `production`)
- `MODEL_PATH` — Path to `Mental_Health_Model.pkl` (relative to `backend/` or absolute)
- `CORS_ORIGINS` — Comma-separated list of allowed frontend origins
- `LOG_LEVEL` — Python log level

### Frontend (`frontend/.env.example`)

- `VITE_API_BASE_URL` — Leave empty in local dev/Docker nginx to use `/api` proxy; set to deployed backend URL (e.g. `https://your-api.onrender.com`) for standalone static hosting.

## Deployment Notes

- **Render**: Use `render.yaml` and set `CORS_ORIGINS` on the backend to your deployed frontend URL, and `VITE_API_BASE_URL` on the frontend to your deployed backend URL.
- **Vercel (Frontend)**: Root directory `frontend/`, uses `frontend/vercel.json` for SPA routing; set `VITE_API_BASE_URL` in project environment variables.
