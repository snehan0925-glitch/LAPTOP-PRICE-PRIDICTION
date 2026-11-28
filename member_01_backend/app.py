"""Flask API for the Laptop Price Prediction."""
from pathlib import Path
import sys
from flask import Flask, jsonify, request, render_template

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from member_01_backend.database import initialise_database, list_laptops, recommend_laptops
from member_03_ml.model import predict_price, train_model, load_training_data, METRICS_PATH
import json

FRONTEND = PROJECT_ROOT / "member_02_frontend"
app = Flask(__name__, template_folder=str(FRONTEND / "templates"),
            static_folder=str(FRONTEND / "static"), static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "service": "Laptop Price Prediction API"})

@app.get("/api/laptops")
def get_laptops():
    return jsonify({"count": len(list_laptops()), "laptops": list_laptops()})

@app.get("/api/model-info")
def model_info():
    metrics = json.loads(METRICS_PATH.read_text()) if METRICS_PATH.exists() else None
    return jsonify({"training_records": len(load_training_data()), "metrics": metrics})

@app.post("/api/predict-price")
def predict():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Send a valid JSON object."}), 400
    try:
        ram = int(payload.get("ram_gb", 8))
        screen = float(payload.get("screen_size", 15.6))
        storage_text = str(payload.get("storage", "512 GB SSD")).lower()
        import re
        match = re.search(r"(\d+(?:\.\d+)?)", storage_text)
        storage_gb = float(match.group(1)) if match else 512
        if "tb" in storage_text: storage_gb *= 1024
        if not 2 <= ram <= 128: raise ValueError("RAM must be between 2 and 128 GB.")
        if not 10 <= screen <= 20: raise ValueError("Screen size must be between 10 and 20 inches.")
        if not 64 <= storage_gb <= 8192: raise ValueError("Storage must be between 64 GB and 8 TB.")
        cleaned = {
            "brand": str(payload.get("brand", "HP"))[:40],
            "processor": str(payload.get("processor", "Intel Core i5"))[:60],
            "ram_gb": ram, "screen_size": screen, "storage_gb": storage_gb
        }
        amount = predict_price(cleaned)
        return jsonify({
            "predicted_price": round(amount, 2), "currency": "INR",
            "notice": "Indicative ML estimate based on a 12-record sample dataset. Actual market prices may differ substantially."
        })
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "The prediction service is temporarily unavailable."}), 500

@app.post("/api/recommend")
def recommend():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Send a valid JSON object."}), 400
    try:
        budget = float(payload.get("budget", 0))
        if not 1000 <= budget <= 10000000:
            raise ValueError("Budget must be between ₹1,000 and ₹1,00,00,000.")
        min_ram = payload.get("min_ram_gb")
        if min_ram is not None:
            min_ram = int(min_ram)
            if not 2 <= min_ram <= 128: raise ValueError("Minimum RAM must be between 2 and 128 GB.")
        brand = payload.get("brand")
        storage = payload.get("storage")
        results = recommend_laptops(budget, str(brand)[:40] if brand else None, min_ram, str(storage)[:20] if storage else None)
        return jsonify({"count": len(results), "recommendations": results})
    except (ValueError, TypeError) as exc:
        return jsonify({"error": str(exc)}), 400

@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Route not found."}), 404

@app.errorhandler(413)
def too_large(_):
    return jsonify({"error": "Request payload is too large."}), 413

def initialise():
    initialise_database()
    if not METRICS_PATH.exists():
        train_model()

if __name__ == "__main__":
    initialise()
    app.run(host="127.0.0.1", port=5000, debug=False)
