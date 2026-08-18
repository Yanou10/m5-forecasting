# m5-demand-forecasting

Hierarchical demand forecasting on the M5 dataset: 28 days ahead, 30,490 products across 3 US states, from 60 million rows of sales history — then turning those forecasts into order quantities under a service-level constraint.

## Pipeline

```
DuckDB (60M rows) → feature engineering → LightGBM → RMSSE evaluation → newsvendor LP
```

**Data.** Sales, calendar and price tables joined and aggregated in DuckDB. Out-of-core by default: the join never needs the whole dataset in memory.

**Features.** Lags, rolling means and standard deviations at several windows, hierarchical means (item, store, state, category), calendar and SNAP-day flags, price change indicators, label encodings.

**Model.** A single global LightGBM model over all series, with a **Tweedie objective**. Retail unit sales are intermittent count data — lots of zeros, occasional spikes — and squared error on that distribution pulls forecasts toward a mean that never occurs. Tweedie handles the zero-inflation directly.

**Evaluation.** RMSSE, broken out by level of the hierarchy, against naive and seasonal-naive baselines. Reporting one aggregate number hides the fact that a model can beat the baseline at the state level while losing at the item level, which is where the ordering decision is actually made.

**Decision.** Forecasts feed a constrained newsvendor allocation solved as a linear program with PuLP: minimise expected shortage and overage cost subject to a budget constraint. The forecast is not the deliverable — the order quantity is.

## Stack

Python · DuckDB · pandas · NumPy · LightGBM · PuLP · Jupyter

## Running it

```bash
pip install -r requirements.txt
# place the M5 CSVs in data/raw/
jupyter lab notebooks/
```

Run the notebooks in order: `01_data.ipynb`, `02_features.ipynb`, `03_model.ipynb`, `04_allocation.ipynb`.

The DuckDB build step is the slow one and caches to `data/m5.duckdb`; later notebooks read from it directly.

## What I would do differently

- Recursive multi-step forecasting compounds error over the 28-day horizon; direct multi-horizon models would be worth the extra training cost.
- No hyperparameter search worth the name — the LightGBM settings are reasonable defaults, not tuned ones.
- The newsvendor step assumes a symmetric cost structure that a real retailer would not have.

## Licence

MIT
