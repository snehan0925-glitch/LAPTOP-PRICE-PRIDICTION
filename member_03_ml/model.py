"""Train and serve a laptop price regression model.

Important: the supplied source CSV has only 12 rows. The model is an
academic demonstration and is not suitable for commercial pricing.
"""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT.parent / "member_01_backend" / "laptops_data.csv"
ARTIFACT_DIR = ROOT / "artifacts"
MODEL_PATH = ARTIFACT_DIR / "laptop_price_model.joblib"
METRICS_PATH = ARTIFACT_DIR / "model_metrics.json"

FEATURES = ["brand", "screen_size", "storage_gb", "ram_gb", "processor"]
NUMERIC = ["screen_size", "storage_gb", "ram_gb"]
CATEGORICAL = ["brand", "processor"]

def _normalise_processor(value):
    value = str(value).lower()
    if "m1" in value or "m2" in value or "m3" in value:
        return "Apple Silicon"
    if "ryzen 7" in value: return "Ryzen 7"
    if "ryzen 5" in value: return "Ryzen 5"
    if "ryzen 3" in value: return "Ryzen 3"
    for level in ("i9", "i7", "i5", "i3"):
        if level in value: return "Intel " + level.upper()
    return value

def load_training_data():
    df = pd.read_csv(DATA_PATH)
    required = {"brand", "price", "size", "storage", "ram", "processor"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    data = pd.DataFrame({
        "brand": df["brand"].astype(str).str.strip().str.title(),
        "screen_size": pd.to_numeric(df["size"], errors="coerce"),
        "storage_gb": df["storage"].astype(str).str.extract(r"(\d+)")[0].astype(float),
        "ram_gb": df["ram"].astype(str).str.extract(r"(\d+)")[0].astype(float),
        "processor": df["processor"].map(_normalise_processor),
        "price": pd.to_numeric(df["price"], errors="coerce")
    }).dropna()
    if len(data) < 5:
        raise ValueError("At least five valid laptop records are required to train.")
    return data

def build_pipeline():
    preprocessor = ColumnTransformer([
        ("numeric", Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), NUMERIC),
        ("categorical", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore"))]), CATEGORICAL)
    ])
    model = ExtraTreesRegressor(n_estimators=250, min_samples_leaf=1, random_state=42)
    return Pipeline([("preprocess", preprocessor), ("regressor", model)])

def train_model():
    data = load_training_data()
    X, y = data[FEATURES], data["price"]
    pipeline = build_pipeline()
    # Leave-one-out validation makes efficient use of this very small dataset.
    predictions = cross_val_predict(pipeline, X, y, cv=LeaveOneOut())
    metrics = {
        "records": int(len(data)),
        "mae_inr": round(float(mean_absolute_error(y, predictions)), 2),
        "rmse_inr": round(float(mean_squared_error(y, predictions) ** 0.5), 2),
        "r2": round(float(r2_score(y, predictions)), 4),
        "validation": "Leave-One-Out Cross-Validation",
        "warning": "Only 12 source records are available; metrics are unstable and predictions are indicative only."
    }
    pipeline.fit(X, y)
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics

def load_model():
    if not MODEL_PATH.exists():
        train_model()
    return joblib.load(MODEL_PATH)

def predict_price(payload):
    row = pd.DataFrame([{
        "brand": str(payload.get("brand", "HP")).strip().title(),
        "screen_size": float(payload.get("screen_size", 15.6)),
        "storage_gb": float(payload.get("storage_gb", 512)),
        "ram_gb": float(payload.get("ram_gb", 8)),
        "processor": _normalise_processor(payload.get("processor", "Intel Core i5"))
    }], columns=FEATURES)
    estimate = float(load_model().predict(row)[0])
    # Avoid impossible negative values from an unconstrained regression model.
    return max(0.0, estimate)

if __name__ == "__main__":
    print(json.dumps(train_model(), indent=2))
