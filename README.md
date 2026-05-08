# Weather Prediction System for Krasnodar Krai

A machine learning system for weather parameter prediction across the municipalities of Krasnodar Krai, Russia. The application provides an interactive web interface for historical data analysis and weather forecasting, as well as a REST API for programmatic access.

## Project Overview

The system predicts eight meteorological parameters:

- **Temperature**: average (`temp`), maximum (`tmax`), minimum (`tmin`)
- **Precipitation**: total daily rainfall (`precipitation`)
- **Solar radiation**: incoming solar energy (`solar_radiation`)
- **Wind**: speed (`wind_speed`) and direction (`wind_direction`)
- **Day length**: hours of daylight (`day_length_hours`)

Predictions are generated based on geographic coordinates, date features, and territorial characteristics (coastal and mountain borders) of each municipality.

## Architecture

```
├── src/                      # Application source code
│   ├── config.py             # Project configuration and paths
│   ├── streamlit_app.py      # Web interface (Streamlit)
│   ├── models/               # Model inference layer
│   │   └── predictor.py     # WeatherPredictor class
│   └── service/              # API layer (FastAPI)
│       ├── main.py           # REST API endpoints
│       └── schemas.py        # Request/response models
├── configs/                  # Configuration files
│   ├── config.yaml           # Application settings
│   └── .env.example          # Environment variables template
├── data/                     # Weather and geographic datasets
├── artifacts/               # Trained model artifacts
├── notebooks/               # Model training and experimentation
├── tests/                    # Automated tests
└── Dockerfile               # Container image definition
```

## Features

- **Interactive web interface** — Select a municipality and date to view historical data or a weather forecast with aggregated metrics
- **Geographic visualization** — Interactive map with municipality boundaries and measurement points
- **REST API** — Programmatic access via FastAPI endpoints
- **Docker support** — Fully containerized deployment
- **Configuration management** — Environment-based settings via `.env`

## Requirements

- Python 3.11+
- pip or Docker (optional)

## Installation

### Standard setup

```bash
pip install -r requirements.txt
```

### Docker setup

```bash
docker build -t weather-prediction .
docker run -p 8501:8501 weather-prediction
```

## Running the Application

### Web Interface (Streamlit)

```bash
PYTHONPATH=. streamlit run src/streamlit_app.py --server.address 0.0.0.0
```

Open `http://localhost:8501` in your browser.

### REST API (FastAPI)

```bash
PYTHONPATH=. uvicorn src.service.main:app --host 0.0.0.0 --port 8000 --reload
```

API documentation available at `http://localhost:8000/docs`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Service health check |
| `GET` | `/regions` | List of available municipalities |
| `GET` | `/metrics` | Request and error metrics |
| `POST` | `/predict` | Weather forecast for a municipality |

### Example Request

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"admin_center": "Краснодар", "date": "2026-06-15"}'
```

## Configuration

Copy the template and adjust as needed:

```bash
cp configs/.env.example .env
```

Available variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `WEATHER_DATA_PATH` | `./data/data.csv` | Path to weather dataset |
| `WEATHER_MODEL_PATH` | `./artifacts/model.pkl` | Path to trained model |
| `WEATHER_GEOJSON_PATH` | `./data/Krasnodar_Municipalities_GeoJson.txt` | Municipality boundaries |
| `LOG_LEVEL` | `INFO` | Logging verbosity |

## Testing

```bash
PYTHONPATH=. pytest tests
```

## Data

The system operates on meteorological data spanning 1995–2023 across all municipalities of Krasnodar Krai. For privacy and size considerations, the full dataset is not stored in the repository. A sample file (`data/sample_data.csv`) demonstrates the data structure.

Required for local execution:

- `data/data.csv`
- `data/Krasnodar_Municipalities_GeoJson.txt`
- `artifacts/model.pkl`

## Model

- **Algorithm**: ExtraTreesRegressor (scikit-learn ensemble)
- **Task**: Multi-output regression
- **Target variables**: 8 meteorological parameters
- **Training split**: 2018–2023; Validation: 2024; Test: 2025

Performance on test set (2025):

| Parameter | MAE | RMSE | R² |
|-----------|-----|------|-----|
| `day_length_hours` | 0.03 | 0.03 | 0.9998 |
| `temp` | 3.24 | 4.20 | 0.8003 |
| `tmin` | 3.27 | 4.37 | 0.7591 |
| `tmax` | 4.01 | 5.18 | 0.7347 |
| `solar_radiation` | 2.07M | 2.74M | 0.7139 |
| `wind_speed` | 1.30 | 1.68 | 0.1059 |
| `precipitation` | 2.68 | 4.18 | −0.2387 |
| `wind_direction` | 88.18 | 103.76 | −0.1474 |

## License

Proprietary. All rights reserved.