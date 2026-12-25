# MeridianRisk — Project Architecture

This document summarizes the end-to-end architecture of **Bad Debt Prediction (MeridianRisk)**, from offline data preparation and ensemble modeling to containerized FastAPI serving on Railway.

## 1. High-Level System Flow

```mermaid
flowchart LR
    A["Raw Source Files<br/>(Excluded from Git)"] --> B["Cleaning & Merge<br/>(91,822 Unique Customers)"]
    B --> C["Feature Sets<br/>Main (18) / Bureau (72) / Combined (90)"]
    C --> D["15 Experiments<br/>5 Algorithms × 3 Feature Sets"]
    D --> E["MLflow Tracking<br/>(Local SQLite + Artifacts)"]
    D --> F["Soft Voting Ensemble<br/>XGBoost + CatBoost + HistGB"]
    F --> G["Deployment Bundle<br/>soft_voting_bundle.joblib + model_info.json"]
    G --> H["FastAPI + Jinja2 Web App<br/>(credit_risk_app/app.py)"]
    H --> I["Docker Container<br/>(Railway Production)"]
```

## 2. Repository Layout

| Path | Purpose |
| --- | --- |
| `credit_risk_app/` | Deployable FastAPI web application, Jinja2 templates, static assets, model bundle, and container configs. |
| `credit_risk_app/models/soft_voting_bundle.joblib` | Trained ensemble bundle (`1.28 MB`) containing the three fitted pipelines, feature list, equal weights, and threshold (`0.50`). |
| `credit_risk_app/models/model_info.json` | Runtime metadata (`deployment_bundle_version`, `model_type`, `base_models`, `threshold`, `feature_columns`). |
| `credit_risk_app/models/customers.csv.gz` | Private customer-level lookup file used at runtime — **excluded from Git**. |
| `notebooks/Bad Debt ML.ipynb` | Sanitized end-to-end notebook covering EDA, cleaning, 15 experiments, SHAP analysis, MLflow logging, and soft-voting assembly. |
| `reports/` | Canonical CSV metrics (`model_comparison_15.csv`, `soft_voting_comparison.csv`, `shap_feature_importance.csv`) and evaluation plots. |
| `docs/` | Architecture documentation (`project_architecture.md`). |

## 3. Inference Pipeline (`credit_risk_app/app.py`)

1. **Startup Loading**: Loads `soft_voting_bundle.joblib`, `model_info.json`, and the runtime `customers.csv.gz` lookup table from `BASE_DIR / "models"`. Validates that all 90 required `feature_columns` exist and that no duplicate Customer IDs exist.
2. **Request Validation (`POST /predict`)**: Accepts form field `customer_id`, trims whitespace, rejects blank or non-digit inputs (`HTTP 400`), and returns `HTTP 404` when no matching customer record is found.
3. **Feature Preparation (`prepare_customer_features`)**: Selects the single customer row in exact `feature_columns` order, casts categorical columns to strings while preserving `NaN` for the fitted imputer.
4. **Soft Voting Prediction (`predict_customer`)**: Computes the class-1 (`Bad`) probability from each base pipeline (`Combined_XGBoost`, `Combined_CatBoost`, `Combined_HistGradientBoosting`), computes the equal-weight average probability, and compares against threshold `0.50` (`>= 0.50 → Bad`, `< 0.50 → Good`).
5. **Presentation Layer**: Renders Jinja2 templates styled with the Soft Slate Light theme (`#E9EEF4` canvas, `#FFFFFF` cards, `#0C203A` navigation). Exposes only 12 self-descriptive profile fields, the risk probability gauge with threshold marker, and a collapsed expandable **Assessment Details** section with dynamic UTC timestamp and metadata from `model_info.json`.

## 4. Security & Data Boundaries

- **No customer-level data in Git**: `Data.xlsm`, `Additional_Info.xlsx`, `customers.csv.gz`, `mlflow.db`, and `mlruns/` are excluded via `.gitignore`.
- **Static mount restriction**: Only `credit_risk_app/static/` is mounted at `/static`; `models/` is never served over HTTP.
- **Unexposed internals**: The public UI intentionally hides raw 90-feature vectors, global/uncomputed SHAP attributions, and individual base-model diagnostic breakdowns until formal authentication and customer-specific explanation pipelines are added.
- **No automated credit decisions**: Predictions are model-estimated probabilities intended solely to support human credit review.

## 5. Container & Railway Deployment

- **Dockerfile**: Uses `python:3.10.22-slim-bookworm`, installs `libgomp1` and `ca-certificates` for XGBoost/CatBoost runtime support, installs pinned dependencies from `requirements.txt`, copies `credit_risk_app/` into `/app`, and runs:
  ```sh
  exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}
  ```
- **Railway Config (`credit_risk_app/railway.toml`)**: Specifies `builder = "DOCKERFILE"`, `dockerfilePath = "Dockerfile"`, `healthcheckPath = "/health"`, `healthcheckTimeout = 120`, and `restartPolicyType = "ON_FAILURE"` (max 3 retries).
- **Important**: `railway.toml` inside `credit_risk_app/` applies when the Railway service root directory is set to `credit_risk_app` (or when deployed directly from inside `credit_risk_app/`).
