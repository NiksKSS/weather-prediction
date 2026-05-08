from __future__ import annotations

import logging
import time

from fastapi import FastAPI, HTTPException, Request

from src.config import DATA_PATH, LOG_LEVEL, MODEL_PATH
from src.models.predictor import WeatherPredictor
from src.service.schemas import HealthResponse, PredictRequest, PredictResponse

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Krasnodar Weather Prediction API",
    description="REST API for predicting weather parameters across Krasnodar Krai municipalities.",
    version="1.0.0",
)

predictor = WeatherPredictor()
metrics = {"requests_total": 0, "predict_requests_total": 0, "predict_errors_total": 0}


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Middleware that logs all incoming HTTP requests with method, path, status code, and latency."""
    start = time.perf_counter()
    metrics["requests_total"] += 1
    response = await call_next(request)
    elapsed_ms = (time.perf_counter() - start) * 1000
    logger.info(
        "%s %s -> %s %.2fms",
        request.method,
        request.url.path,
        response.status_code,
        elapsed_ms,
    )
    return response


@app.get("/health", response_model=HealthResponse)
def health():
    """Returns the current service status and paths to loaded resources."""
    return HealthResponse(status="ok", model_path=str(MODEL_PATH), data_path=str(DATA_PATH))


@app.get("/regions")
def regions():
    """Returns the list of all available municipalities in the dataset."""
    return predictor.available_regions()


@app.get("/metrics")
def get_metrics():
    """Returns internal service metrics: total requests, prediction requests, and errors."""
    return metrics


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    """Generates a weather forecast for the specified municipality and date."""
    try:
        metrics["predict_requests_total"] += 1
        result = predictor.predict_region(
            admin_center=request.admin_center,
            forecast_date=request.date,
            lat=request.lat,
            lon=request.lon,
        )
        return PredictResponse(
            admin_center=result["admin_center"],
            date=result["date"],
            points_used=result["points_used"],
            predictions=result["prediction"],
        )
    except Exception as e:
        metrics["predict_errors_total"] += 1
        logger.error("Prediction error: %s", str(e))
        raise HTTPException(status_code=500, detail="Prediction failed")