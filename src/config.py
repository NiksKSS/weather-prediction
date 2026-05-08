from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]

try:
    from dotenv import load_dotenv
    load_dotenv(PROJECT_ROOT / "configs" / ".env")
except ImportError:
    pass

DATA_PATH = Path(os.getenv("WEATHER_DATA_PATH", PROJECT_ROOT / "data" / "data.csv"))
MODEL_PATH = Path(os.getenv("WEATHER_MODEL_PATH", PROJECT_ROOT / "artifacts" / "model.pkl"))
GEOJSON_PATH = Path(
    os.getenv(
        "WEATHER_GEOJSON_PATH",
        PROJECT_ROOT / "data" / "Krasnodar_Municipalities_GeoJson.txt",
    )
)

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

TARGET_VARS = [
    "precipitation",
    "temp",
    "tmax",
    "tmin",
    "solar_radiation",
    "wind_speed",
    "wind_direction",
    "day_length_hours",
]

TARGET_UNITS = {
    "precipitation": "mm",
    "temp": "C",
    "tmax": "C",
    "tmin": "C",
    "solar_radiation": "W/m2",
    "wind_speed": "m/s",
    "wind_direction": "deg",
    "day_length_hours": "h",
}

FEATURE_COLUMNS = [
    "lat",
    "lon",
    "month",
    "day",
    "dayofyear",
    "sea_border",
    "mountain_border",
    "admin_center",
]