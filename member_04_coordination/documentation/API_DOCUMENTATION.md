# API Documentation

Base URL: `http://127.0.0.1:5000`

- `GET /api/health` — service health.
- `GET /api/laptops` — laptop catalogue.
- `GET /api/model-info` — training row count and evaluation metadata.
- `POST /api/predict-price` — estimated price.
- `POST /api/recommend` — catalogue filters.

Prediction JSON example:
```json
{
  "brand": "HP",
  "processor": "Intel Core i5",
  "ram_gb": 16,
  "storage": "512 GB SSD",
  "screen_size": 15.6,
  "graphics": "Intel",
  "operating_system": "Windows 11"
}
```

Recommendation JSON example:
```json
{
  "budget": 60000,
  "brand": "HP",
  "min_ram_gb": 8,
  "storage": "512GB"
}
```

Prediction features actually learned by the model are brand, processor family, RAM, storage capacity and screen size. GPU, operating system, weight, resolution and product type are accepted by the form but are not model features because the supplied dataset has no corresponding columns.
