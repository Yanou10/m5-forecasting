from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parent.parent
DATA_RAW = ROOT / "data" / "raw"
DATA_INTERIM = ROOT / "data" / "interim"
DATA_PROCESSED = ROOT / "data" / "processed"
DB_PATH = ROOT / "db" / "m5.duckdb"
FIGURES = ROOT / "figures"
RESULTS = ROOT / "results"

for folder in [DATA_RAW, DATA_INTERIM, DATA_PROCESSED, DB_PATH.parent, FIGURES, RESULTS]:
    folder.mkdir(parents=True, exist_ok=True)


def get_connection(read_only=False):
    con = duckdb.connect(str(DB_PATH), read_only=read_only)
    con.execute("PRAGMA memory_limit='8GB'")
    con.execute("PRAGMA threads=8")
    return con


def rmsse(y_true, y_pred, y_train):
    import numpy as np
    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)
    y_train = np.asarray(y_train)
    naive_errors = np.diff(y_train) ** 2
    scale = naive_errors.mean()
    if scale == 0:
        return 0.0
    return float(((y_true - y_pred) ** 2).mean() / scale) ** 0.5
