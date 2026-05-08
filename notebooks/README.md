# Notebooks

## train_model.ipynb

Model training and evaluation notebook. Contains:

1. **Data Loading and Splitting** — Temporal split: Train (2018–2023), Validation (2024), Test (2025)
2. **Baseline Models** — Linear regression and decision tree for comparison
3. **Evaluation Metrics** — MAE, RMSE, R²
4. **Hyperparameter Tuning** — `RandomizedSearchCV` over `ExtraTreesRegressor` parameters
5. **Final Model Training** — Retrained on the full training set with optimal parameters
6. **Performance Report** — Per-target metric tables and analysis

## Usage

Open in Jupyter, VS Code with Jupyter extension, or Google Colab.

```bash
jupyter notebook notebooks/train_model.ipynb
```