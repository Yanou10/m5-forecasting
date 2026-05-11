# M5 Forecasting — Hierarchical Demand Prediction

A submission for the [M5 Forecasting Accuracy](https://www.kaggle.com/competitions/m5-forecasting-accuracy)
Kaggle competition: predict 28 days of unit sales for 30,490 Walmart products
across 3 states.

## Stack

- **DuckDB** — local analytical database (60M rows, ~2 GB)
- **Python** — pandas, LightGBM, PuLP
- **Jupyter** — notebooks run in numerical order

## Setup

```bash
pip install -r requirements.txt
```

A Kaggle API token (`~/.kaggle/kaggle.json`, `chmod 600`) is needed for the
data download in the first notebook.

## Notebooks

```
01_data_preparation       Download, build star schema, unpivot, quick EDA
02_feature_engineering    Lags, rolling stats, hierarchical means, encodings
03_model_training         Global LightGBM with Tweedie objective
04_evaluation             Baselines vs LightGBM, RMSSE by hierarchy level
05_inventory_decision     Constrained Newsvendor allocation (PuLP)
```

Each notebook reads what the previous one produced, either from
`db/m5.duckdb` or from `data/processed/`.

## Output

- `results/predictions.parquet` — 28-day forecasts per (item, store)
- `results/rmsse_scores.csv` — model comparison at multiple hierarchy levels
- `results/inventory_allocation.csv` — final order quantities
- `figures/` — plots
