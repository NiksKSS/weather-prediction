# Configuration

## Files

- `.env.example` — Template for environment variables. Copy to `.env` and adjust paths as needed.
- `config.yaml` — Human-readable application configuration: paths, service parameters, model settings.

## Environment Variables

| Variable | Description |
|----------|-------------|
| `WEATHER_DATA_PATH` | Path to the weather dataset (CSV) |
| `WEATHER_MODEL_PATH` | Path to the trained model artifact |
| `WEATHER_GEOJSON_PATH` | Path to the municipality GeoJSON boundaries |
| `LOG_LEVEL` | Logging level (`DEBUG`, `INFO`, `WARNING`, `ERROR`) |