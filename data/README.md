# Data

Meteorological and geographic datasets for Krasnodar Krai municipalities.

## Files

- `sample_data.csv` — Sample of the data structure (safe to commit)
- `data.csv` — Full dataset (not committed; see below)
- `Extended_climate_data.csv` — Raw climate observations
- `Krasnodar_day_length_1995_2025.csv` — Day length data
- `Krasnodar_infrastructure_1995_2025.csv` — Geographic and infrastructure features
- `Krasnodar_Municipalities_GeoJson.txt` — Municipality boundary polygons
- `Krasnodar_Region_GeoJson.txt` — Regional boundary
- `preprocess_data.ipynb` — Data preparation and exploratory analysis notebook

## Data Policy

Large CSV files are excluded from version control to keep the repository lightweight. Required files for local execution:

- `data/data.csv`
- `data/Krasnodar_Municipalities_GeoJson.txt`
- `artifacts/model.pkl`

No personal data, passwords, or tokens are contained in the datasets.