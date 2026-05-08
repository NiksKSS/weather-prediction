# Source Code

## Files

- `config.py` — Project configuration (paths, target variables, feature columns)
- `streamlit_app.py` — Web interface with historical data viewer, weather forecast, and map
- `models/predictor.py` — `WeatherPredictor` class for model loading and inference
- `service/main.py` — FastAPI REST API entry point
- `service/schemas.py` — Pydantic request/response models

## Running the Web Interface

```bash
PYTHONPATH=. streamlit run src/streamlit_app.py --server.address 0.0.0.0
```

Open `http://localhost:8501` in your browser.

## Interface Layout

1. **Sidebar** — Map layer selection
2. **Tab: Weather History** — Historical data for a selected municipality and date
3. **Tab: Weather Forecast** — Predicted parameters for a future date
4. **Tab: Weather Map** — Geographic visualization with predicted values at measurement points