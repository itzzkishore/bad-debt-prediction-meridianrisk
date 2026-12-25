"""
BAD DEBT PREDICTION - CREDIT RISK CHECK

Application workflow:
1. Accept Customer ID.
2. Retrieve customer information.
3. Apply the three trained preprocessing pipelines.
4. Generate individual model probabilities.
5. Combine probabilities using Soft Voting.
6. Display estimated risk probability, threshold comparison, and final result.
"""
import traceback
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

BUNDLE_PATH = MODEL_DIR / "soft_voting_bundle.joblib"
CUSTOMER_PATH = MODEL_DIR / "customers.csv.gz"
INFO_PATH = MODEL_DIR / "model_info.json"

app = FastAPI(
    title="Bad Debt Prediction System",
    description="Customer credit risk prediction using Soft Voting Ensemble",
    version="1.0.0"
)

# Mount only public frontend static assets (never the models/ directory)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


# ============================================================
# 2. LOAD MODEL AND CUSTOMER DATA
# ============================================================

for path in [BUNDLE_PATH, CUSTOMER_PATH, INFO_PATH]:
    if not path.exists():
        raise FileNotFoundError(
            f"Required application file not found: {path}"
        )

# Load trained ensemble bundle
ensemble_bundle = joblib.load(BUNDLE_PATH)

# Load model configuration
with open(INFO_PATH, "r") as file:
    model_info = json.load(file)

# Load customer lookup data
customers_df = pd.read_csv(
    CUSTOMER_PATH,
    compression="gzip",
    dtype={"Customer": "string"}
)

customers_df["Customer"] = (
    customers_df["Customer"].str.strip()
)

feature_columns = ensemble_bundle["feature_columns"]

# Validate customer data structure
missing_columns = [
    col for col in feature_columns
    if col not in customers_df.columns
]

if missing_columns:
    raise ValueError(
        f"Customer data is missing required features: {missing_columns}"
    )

if customers_df["Customer"].duplicated().any():
    raise ValueError("Duplicate Customer IDs found in lookup data.")

# Retrieve ensemble configuration
base_models = ensemble_bundle["models"]

threshold = float(ensemble_bundle["threshold"])

weights = ensemble_bundle["weights"]

if set(base_models) != set(weights):
    raise ValueError("Ensemble models and weights do not match.")

if sum(weights.values()) <= 0:
    raise ValueError("Invalid ensemble weights.")

print("Application models loaded successfully!")
print("Customer records:", len(customers_df))
print("Number of features:", len(feature_columns))
print("Base models:", list(base_models.keys()))


# ============================================================
# 3. PREPARE CUSTOMER FEATURES
# ============================================================

def prepare_customer_features(customer_record):

    # Convert the single customer record into a 2D DataFrame
    features = pd.DataFrame(
        [customer_record.reindex(feature_columns).to_dict()],
        columns=feature_columns
    )

    # Identify categorical columns from the fitted preprocessor
    preprocessor = next(iter(base_models.values())).named_steps[
        "preprocessor"
    ]

    categorical_columns = []

    for name, transformer, columns in preprocessor.transformers_:

        if name == "categorical":
            categorical_columns.extend(list(columns))

    # Convert categorical values into strings.
    # Preserve actual missing values for the fitted imputer.
    for col in categorical_columns:

        features[col] = features[col].map(
            lambda value:
                str(value) if pd.notna(value) else np.nan
        )

    return features


# ============================================================
# 4. GENERATE SOFT VOTING PREDICTION
# ============================================================

def predict_customer(customer_record):

    features = prepare_customer_features(customer_record)

    individual_scores = {}
    weighted_probability = 0.0

    for model_name, pipeline in base_models.items():

        # Identify the Bad class (1)
        classes = list(
            pipeline.named_steps["model"].classes_
        )

        bad_index = classes.index(1)

        # Generate probability of Bad
        bad_probability = float(
            pipeline.predict_proba(features)[0, bad_index]
        )

        individual_scores[model_name] = bad_probability

        # Add weighted probability
        weighted_probability += (
            bad_probability * weights[model_name]
        )

    # Normalize weights
    final_risk = weighted_probability / sum(weights.values())

    # Final classification
    verdict = (
        "Bad" if final_risk >= threshold else "Good"
    )

    # Follow the confidence-score calculation
    # demonstrated by the mentor
    if verdict == "Good":
        confidence_score = (1 - final_risk) * 100
    else:
        confidence_score = final_risk * 100

    return {
        "raw_risk": final_risk,
        "threshold": threshold,
        "verdict": verdict,
        "confidence_score": confidence_score,
        "individual_scores": individual_scores
    }


# ============================================================
# 5. PRESENTATION HELPERS (READ-ONLY VIEW MODELS)
# ============================================================

MODEL_SUMMARY = {
    "model_type": model_info.get("model_type", "Soft Voting Ensemble"),
    "threshold": float(model_info.get("threshold", threshold)),
    "base_model_count": len(base_models),
    "customer_records": len(customers_df),
    "feature_count": len(feature_columns),
}


def _get_field(record, column):
    if column not in record.index:
        return None
    return record[column]


def _format_text_item(label, value):
    if value is None or pd.isna(value):
        return {"label": label, "value": "Not recorded", "is_missing": True, "numeric": False, "tone": None}
    text = str(value).strip()
    if not text or text == "-":
        return {"label": label, "value": "Not recorded", "is_missing": True, "numeric": False, "tone": None}
    return {"label": label, "value": text, "is_missing": False, "numeric": False, "tone": None}


def _format_number_item(label, value, suffix="", alert_if_positive=False):
    if value is None or pd.isna(value):
        return {"label": label, "value": "Not recorded", "is_missing": True, "numeric": False, "tone": None}
    try:
        num = float(value)
    except (TypeError, ValueError):
        return _format_text_item(label, value)

    if num.is_integer():
        formatted = f"{int(num):,}"
    else:
        formatted = f"{num:,.2f}"

    if suffix:
        formatted = f"{formatted}{suffix}"

    tone = "alert" if alert_if_positive and num > 0 else None
    return {"label": label, "value": formatted, "is_missing": False, "numeric": True, "tone": tone}


def build_customer_summary(customer_record):
    """Build a curated summary using only self-descriptive source fields.

    Coded or undocumented fields (e.g., EMPLOYED_STATUS, EMPLOYED_TYPE,
    SCORE_BAND_CR22, WORST_12M, and VCR* bureau fields) are intentionally
    omitted because no formal column dictionary defines their values.
    """
    return [
        {
            "title": "Credit Bureau & Enquiries",
            "icon": "score",
            "fields": [
                _format_number_item("Risk Score", _get_field(customer_record, "RISK_SCORE")),
                _format_text_item("Bureau Enquiries (12 Months)", _get_field(customer_record, "BUREAU_ENQUIRIES_12_MONTHS")),
                _format_number_item("Enquiries (6 Months)", _get_field(customer_record, "ENQUIRIES_6M")),
                _format_number_item("Enquiries (12 Months)", _get_field(customer_record, "ENQUIRIES_12M")),
            ],
        },
        {
            "title": "Payment History & Defaults",
            "icon": "delinquency",
            "fields": [
                _format_text_item("Current Bureau Default", _get_field(customer_record, "BUREAU_DEFAULT")),
                _format_number_item("Default Amount", _get_field(customer_record, "DEFAULT_AMT"), alert_if_positive=True),
                _format_number_item("Defaults (12 Months)", _get_field(customer_record, "DEFAULTS_12M"), alert_if_positive=True),
                _format_number_item("Derogatories", _get_field(customer_record, "DEROGATORIES"), alert_if_positive=True),
            ],
        },
        {
            "title": "Applicant Profile",
            "icon": "profile",
            "fields": [
                _format_text_item("Residential Status", _get_field(customer_record, "RESIDENTIAL")),
                _format_text_item("Driver Licence Check", _get_field(customer_record, "LICENCE_AVAILABLE")),
                _format_text_item("Document Type", _get_field(customer_record, "DOC_TYPE")),
                _format_text_item("Visa Type", _get_field(customer_record, "VISA_TYPE")),
            ],
        },
    ]


def build_assessment_details():
    """Prepare compact assessment metadata read from model_info.json."""
    now_utc = datetime.now(timezone.utc)
    dataset_prefix = f"{model_info.get('dataset_version', '')}_"
    base_names = [
        name[len(dataset_prefix):] if dataset_prefix != "_" and name.startswith(dataset_prefix) else name
        for name in model_info.get("base_models", list(base_models.keys()))
    ]
    configured_threshold = float(model_info.get("threshold", threshold))
    return {
        "date": now_utc.strftime("%Y-%m-%d"),
        "time": now_utc.strftime("%H:%M:%S UTC"),
        "model_name": model_info.get("model_type", "Soft Voting Ensemble"),
        "base_algorithms": ", ".join(base_names),
        "deployment_bundle_version": model_info.get("deployment_bundle_version", "Not specified"),
        "threshold": configured_threshold,
    }


def render_page(
    request: Request,
    customer_id: str = "",
    result=None,
    customer_record=None,
    error=None,
    error_detail=None,
    error_type=None,
    status_code: int = 200,
):
    context = {
        "customer_id": customer_id,
        "result": result,
        "summary_sections": build_customer_summary(customer_record) if customer_record is not None else None,
        "assessment_details": build_assessment_details() if result is not None else None,
        "error": error,
        "error_detail": error_detail,
        "error_type": error_type,
        "model_summary": MODEL_SUMMARY,
    }
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context=context,
        status_code=status_code,
    )


# ============================================================
# 6. HOME PAGE
# ============================================================

@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return render_page(request)


# ============================================================
# 7. CUSTOMER ID PREDICTION ENDPOINT
# ============================================================

@app.post("/predict", response_class=HTMLResponse)
def predict(request: Request, customer_id: str = Form(...)):

    customer_id = customer_id.strip()

    # Handle blank Customer ID
    if not customer_id:

        return render_page(
            request=request,
            customer_id="",
            error="Please enter a Customer ID to run a credit risk assessment.",
            error_detail="Enter a valid numeric customer reference and submit again.",
            error_type="invalid_input",
            status_code=400,
        )

    # Handle malformed (non-digit) Customer ID
    if not customer_id.isdigit():

        return render_page(
            request=request,
            customer_id=customer_id,
            error="Customer IDs must contain digits only.",
            error_detail="Remove any letters, spaces, or special characters and try again.",
            error_type="invalid_input",
            status_code=400,
        )

    # Find the customer record
    matching_rows = customers_df[
        customers_df["Customer"] == customer_id
    ]

    # Handle unknown Customer ID
    if matching_rows.empty:

        return render_page(
            request=request,
            customer_id=customer_id,
            error="No customer record matches the entered reference in the current portfolio dataset.",
            error_detail=f"Searched reference: {customer_id}. Verify the Customer ID for accuracy and try again.",
            error_type="not_found",
            status_code=404,
        )

    # Retrieve customer record
    customer_record = matching_rows.iloc[0]

    try:

        # Generate model prediction
        result = predict_customer(customer_record)

        return render_page(
            request=request,
            customer_id=customer_id,
            result=result,
            customer_record=customer_record,
        )

    except Exception:

        print("\nPREDICTION ERROR:")
        traceback.print_exc()

        return render_page(
            request=request,
            customer_id=customer_id,
            error="An unexpected error occurred while evaluating this customer record.",
            error_detail="No risk estimate was generated. Please try again shortly or contact technical support.",
            error_type="system_error",
            status_code=500,
        )


# ============================================================
# 8. HEALTH CHECK
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "project": "Bad Debt Prediction",
        "model": "Soft Voting Ensemble",
        "customer_records": len(customers_df),
        "feature_count": len(feature_columns)
    }
