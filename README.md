# VALUATION.AI — Maharashtra House Price Prediction & Market Analytics System

A full-stack Flask application that predicts residential property prices across major
cities and localities of Maharashtra, backed by a multi-model ML pipeline
(Linear Regression, Random Forest, Gradient Boosting, XGBoost, LightGBM) with
automatic best-model selection.

## Features
- Auth (register/login/logout) via Flask-Login, hashed passwords (Werkzeug)
- Modular Flask blueprints: auth, main, prediction, analytics, admin
- Dark glassmorphism UI, responsive sidebar dashboard, Bootstrap 5 + Chart.js
- Real-time price prediction with: estimated price, price/sqft, price range,
  confidence score, similar-property comparison, market trend, investment
  recommendation, 1/3/5-year forecast
- Prediction history per user + downloadable PDF valuation reports (ReportLab)
- Market Analytics & locality-wise Market Trends pages with interactive charts
- Admin panel: platform stats, user management, contact message triage

## ⚠️ Important note on the dataset
This project was built in a sandboxed environment **without internet access**,
so a live Kaggle dataset could not be downloaded during generation. Instead,
`ml/generate_dataset.py` builds a large (16,000+ row), locality-level synthetic
transaction dataset **seeded from real, publicly documented price benchmarks**
for 63 localities across 14 Maharashtra cities (rate bands consistent with
what portals like 99acres / MagicBricks / Housing.com report), with realistic
variance driven by BHK, area, age, floor, furnishing and amenities, plus a
6-year historical trend per locality for CAGR/forecast modelling.

**To use a real Kaggle dataset instead (recommended for final submission):**
1. Download a Maharashtra/India housing dataset from Kaggle (e.g. search
   "Magicbricks India housing", "99acres real estate", "India house price
   Maharashtra").
2. Save it as `ml/data/maharashtra_housing.csv` with the same columns as the
   generated file (see the top of `ml/generate_dataset.py` / `ml/train_model.py`
   for the exact schema: city, locality, tier, property_type, bhk,
   carpet_area_sqft, builtup_area_sqft, bathrooms, parking, floor,
   total_floors, property_age_years, furnishing, amenities,
   nearby_facilities, transaction_year, price_per_sqft, price).
3. Re-run `python ml/train_model.py` — no other code changes needed.

## Project Structure
```
valuation_ai/
├── app.py                     # Flask app factory + entrypoint
├── config.py
├── extensions.py               # db, login_manager
├── models.py                   # User, PredictionHistory, ContactMessage
├── blueprints/
│   ├── auth/routes.py
│   ├── main/routes.py
│   ├── prediction/routes.py
│   ├── analytics/routes.py
│   └── admin/routes.py
├── ml/
│   ├── generate_dataset.py     # builds ml/data/maharashtra_housing.csv
│   ├── train_model.py          # trains & compares 5 models, saves best
│   ├── predict.py              # real-time inference service
│   ├── data/maharashtra_housing.csv
│   └── models/                 # best_model.pkl, preprocessor.pkl, metadata
├── utils/pdf_report.py         # PDF report generator
├── templates/                  # Jinja2 templates (base.html + app_base.html)
├── static/css/style.css        # dark glassmorphism design system
└── static/js/main.js
```

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 1. Generate the dataset (or drop in your own Kaggle CSV first)
python ml/generate_dataset.py

# 2. Train models & select the best performer
python ml/train_model.py

# 3. Run the app
python app.py
```

Visit `http://localhost:5000`.

**Default admin login:** `admin@valuationai.com` / `Admin@123`
(change this immediately in a real deployment — see `app.py::_ensure_admin`)

## Tech Stack
Python, Flask, Flask-SQLAlchemy, Flask-Login, SQLite, Bootstrap 5, Chart.js,
Scikit-Learn, XGBoost, LightGBM, ReportLab.

## Notes for submission / portfolio use
- Set a strong `SECRET_KEY` env var in production.
- Swap SQLite for PostgreSQL/MySQL by changing `DATABASE_URL`.
- Retrain (`python ml/train_model.py`) any time the dataset changes — the
  best model is re-selected automatically by composite R²/MAE/RMSE score.
