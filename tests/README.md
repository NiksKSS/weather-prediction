# Tests

## test_api_contract.py

API contract tests covering:

- `GET /health` — Health endpoint response structure
- `GET /regions` — Availability of municipality list
- `POST /predict` — Valid prediction request and error handling

## Running Tests

```bash
PYTHONPATH=. pytest tests
```