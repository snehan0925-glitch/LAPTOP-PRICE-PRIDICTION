# Member 3 — ML / Development

`model.py` prepares the supplied CSV data, builds an Extra Trees regression pipeline, evaluates it with Leave-One-Out Cross-Validation, saves the trained model with Joblib, and exposes `predict_price()` for the Flask backend.

## Train the model manually

Run these commands from the main **Laptop Price Prediction** project folder after installing `requirements.txt`:

```powershell
python -m member_03_ml.model
```

The model and metrics are saved automatically in `member_03_ml/artifacts/`. The main application also trains the model automatically on first startup when the saved artifacts are not present.

**Data limitation:** the supplied dataset contains only 12 records. The model and metrics are provided for an academic demonstration; they do not establish production-grade or reliable market-price accuracy. Add a larger, representative and permitted dataset before making real-world accuracy claims.
