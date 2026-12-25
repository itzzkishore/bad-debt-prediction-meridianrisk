# Bad Debt Prediction — MeridianRisk

End-to-end **Bad Debt Prediction / Credit Risk Assessment** system built with **five Machine Learning algorithms**, a **Soft Voting Ensemble**, **FastAPI**, **Jinja2**, **Docker**, and **Railway**.

> **Live Application:** [https://meridianrisk-app-production.up.railway.app/](https://meridianrisk-app-production.up.railway.app/)

---

## 1. Project Overview

MeridianRisk predicts the probability that a customer credit profile will fall into the **Bad** class (`1`) versus the **Good** class (`0`) using a trained **Soft Voting Ensemble** over 90 combined application and credit-bureau features. The trained ensemble is served through a clean, bank-oriented FastAPI web interface designed for internal credit review workflows.

> **Important disclaimer:** This application provides a **model-based credit risk estimate** to support human credit review. It does **not** automatically approve or reject loans, and the estimated risk probability is a direct model output (not necessarily calibrated) rather than a statistical confidence interval or confidence score.

---

## 2. Business Problem

In retail and consumer lending, bad debt (loan defaults) represents a major driver of credit loss. Because defaults are typically a minority outcome, standard accuracy alone can hide poor detection of high-risk profiles. Risk analysts need a transparent, fast lookup tool that flags potentially higher-risk customers for further review while minimizing unnecessary manual review of lower-risk profiles.

---

## 3. Project Objectives

- Merge, clean, and audit main application data with supplementary credit-bureau records.
- Benchmark five classification algorithms across three feature scopes (**15 experiments** total).
- Handle severe class imbalance (**91.85% Good / 8.15% Bad**) using class weighting and appropriate evaluation metrics (**PR-AUC**, **ROC-AUC**, **Recall**, **Balanced Accuracy**).
- Combine the strongest Combined-dataset models into an equal-weight **Soft Voting Ensemble**.
- Track experiments and artifacts using **MLflow**.
- Deploy a responsive, containerized **FastAPI** web application (**MeridianRisk**) on **Railway** without exposing raw training or customer-level datasets in source control.

---

## 4. Dataset Overview

Two source workbooks were combined for modeling (excluded from this public repository for privacy):

| Source | Rows | Columns | Duplicate Rows | Repeated IDs | Missing Cells |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main dataset (`Data.xlsm`) | 91,849 | 23 | 0 | 0 | 0 |
| Additional bureau dataset (`Additional_Info.xlsx`) | 104,972 | 76 | 3,346 | 3,644 | 229,086 |

*Raw source files and the runtime customer lookup file (`customers.csv.gz`) are intentionally excluded from GitHub.*

---

## 5. Data Cleaning & Preprocessing

1. **Left Join**: Merged the main and bureau datasets on `Customer` (`95,309 × 99`: `92,177` matched, `3,132` left-only, `0` right-only).
2. **Column Removal**: Dropped five specified columns (`AGENCY_AMT`, `MTH_TILL_AGENCY`, `NO_MONTHS_VCR228`, `NO_SUM_VCR053`, `NO_MONTHS_VCR258`).
3. **Deduplication**: Removed `3,460` exact duplicate rows (`91,849 × 93`, zero repeated Customer IDs).
4. **Target Filtering**: Removed `27` rejected records, yielding **`91,822` unique customers**.
5. **Overlapping Column Resolution**: Retained the Main dataset version of `CD_STS_RESIDENTIAL` (`88,432` matching and `29` differing among `88,461` populated pairs) → `91,822 × 92` (`90` predictor features + `Customer` + `OUTCOME`).
6. **Missing Values**: `73` columns contain missing values (`257,469` total missing cells), handled inside fitted scikit-learn pipelines to prevent data leakage.

---

## 6. Exploratory Data Analysis (Summary)

- Dataset contains a mix of numerical credit/enquiry/account features and categorical bureau/applicant descriptors.
- Bureau fields exhibit substantial missingness (`12.04%` in `EMPLOYED_STATUS` / `EMPLOYED_TYPE` / `EMPLOYED_NO_MTHS`, `~4.88%` in `DOC_TYPE` / `VISA_TYPE`, and `3.41%` for unmatched bureau records).
- Several source columns use compact internal codes without a supplied formal column dictionary; the notebook deliberately avoids inventing ratios or unverified business meanings.

---

## 7. Class Imbalance

The final modeling dataset (`91,822` records) is strongly imbalanced:

| Outcome | Label | Count | Percentage |
| --- | :---: | ---: | ---: |
| **Good** | `0` | 84,341 | 91.85% |
| **Bad** | `1` | 7,481 | 8.15% |

A single **80:20 stratified split** was reused across all experiments:
- **Training set**: `73,457` rows (`91.85%` Good / `8.15%` Bad)
- **Test set**: `18,365` rows (`16,869` Good / `1,496` Bad)

Because the Bad class is only `8.15%`, ranking metrics (**PR-AUC**, **ROC-AUC**) and minority-class **Recall** / **Balanced Accuracy** are emphasized alongside standard Accuracy.

---

## 8. Feature Engineering & Preprocessing Pipelines

No synthetic ratios or speculative domain features were invented. Source-level predictors were prepared inside scikit-learn `Pipeline` objects fitted **strictly on the training split**:

- **Numerical columns**: median imputation followed by standardization.
- **Categorical columns**: missing values filled with literal `"Missing"`, then One-Hot Encoded.
- Mixed-value status fields (`NO_STATUS_VCR183`, `CD_STS_VCR184`) are explicitly treated as categorical and One-Hot Encoded.

---

## 9. Five Algorithms Evaluated

1. **Logistic Regression**
2. **Random Forest**
3. **XGBoost**
4. **CatBoost**
5. **HistGradientBoosting**

---

## 10. Three Dataset Versions

| Version | Feature Count | Description |
| --- | ---: | --- |
| **Main** | 18 | Retained application predictors from the primary dataset |
| **Bureau** | 72 | Retained credit-bureau predictors from the supplementary dataset |
| **Combined** | 90 | All retained Main + Bureau predictors (no duplicate feature names) |

---

## 11. Comparison of All 15 Experiments

Sorted by **PR-AUC** (full CSV: [`reports/model_comparison_15.csv`](reports/model_comparison_15.csv)):

| Dataset | Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | PR-AUC | Balanced Accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Combined | XGBoost | 0.7345 | 0.1836 | 0.6551 | 0.2868 | 0.7754 | 0.3086 | 0.6983 |
| Bureau | XGBoost | 0.7473 | 0.1881 | 0.6337 | 0.2900 | 0.7721 | 0.3059 | 0.6955 |
| Bureau | CatBoost | 0.7280 | 0.1805 | 0.6604 | 0.2835 | 0.7741 | 0.3058 | 0.6972 |
| Combined | CatBoost | 0.7231 | 0.1787 | 0.6671 | 0.2818 | 0.7763 | 0.3052 | 0.6976 |
| Combined | HistGradientBoosting | 0.7209 | 0.1778 | 0.6698 | 0.2811 | 0.7738 | 0.2978 | 0.6976 |
| Combined | Logistic Regression | 0.7031 | 0.1689 | 0.6745 | 0.2701 | 0.7687 | 0.2938 | 0.6900 |
| Bureau | HistGradientBoosting | 0.7373 | 0.1827 | 0.6404 | 0.2842 | 0.7696 | 0.2933 | 0.6931 |
| Bureau | Logistic Regression | 0.7038 | 0.1697 | 0.6771 | 0.2714 | 0.7642 | 0.2906 | 0.6916 |
| Main | XGBoost | 0.7196 | 0.1737 | 0.6497 | 0.2741 | 0.7622 | 0.2868 | 0.6878 |
| Main | CatBoost | 0.7036 | 0.1682 | 0.6684 | 0.2687 | 0.7633 | 0.2845 | 0.6876 |
| Main | Logistic Regression | 0.6913 | 0.1634 | 0.6771 | 0.2633 | 0.7602 | 0.2819 | 0.6848 |
| Main | HistGradientBoosting | 0.7068 | 0.1702 | 0.6705 | 0.2714 | 0.7624 | 0.2785 | 0.6903 |
| Combined | Random Forest | 0.9027 | 0.3088 | 0.1571 | 0.2082 | 0.7358 | 0.2150 | 0.5630 |
| Main | Random Forest | 0.8129 | 0.1845 | 0.3790 | 0.2481 | 0.7066 | 0.2068 | 0.6152 |
| Bureau | Random Forest | 0.8961 | 0.2708 | 0.1631 | 0.2036 | 0.7210 | 0.2018 | 0.5621 |

---

## 12. Soft Voting Ensemble Architecture

The deployed model combines the three strongest **Combined**-dataset gradient boosting pipelines using **equal-weight probability averaging**:

```text
Combined_XGBoost (weight: 1/3)               ─┐
Combined_CatBoost (weight: 1/3)              ─┼─► Mean P(Bad = 1) ─► Threshold (0.50) ─► Good / Bad
Combined_HistGradientBoosting (weight: 1/3)  ─┘
```

For each customer record, each pipeline independently applies its own fitted preprocessor to the 90 raw input features and outputs `P(Bad = 1)`. The three probabilities are averaged equally, and a customer is classified as **Bad** if the average probability is `>= 0.50`, or **Good** if `< 0.50`.

---

## 13. Soft Voting Ensemble Evaluation Results

Source: [`reports/soft_voting_comparison.csv`](reports/soft_voting_comparison.csv) (evaluated on the `18,365`-row held-out test set at threshold `0.50`):

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | PR-AUC | Balanced Accuracy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Combined Soft Voting Ensemble** | **0.7276** | **0.1815** | **0.6678** | **0.2854** | **0.7771** | **0.3070** | **0.7003** |
| Combined XGBoost | 0.7325 | 0.1823 | 0.6551 | 0.2852 | 0.7756 | 0.3081 | 0.6972 |
| Combined CatBoost | 0.7224 | 0.1783 | 0.6671 | 0.2814 | 0.7762 | 0.3046 | 0.6972 |
| Combined HistGradientBoosting | 0.7207 | 0.1777 | 0.6698 | 0.2809 | 0.7738 | 0.2977 | 0.6975 |

**Confusion Matrix (Soft Voting Ensemble, threshold `0.50`):**

| | Predicted Good (`0`) | Predicted Bad (`1`) |
| --- | ---: | ---: |
| **Actual Good (`0`)** | 12,363 | 4,506 |
| **Actual Bad (`1`)** | 497 | 999 |

*Note on probability interpretation:* The ensemble output is a raw averaged model probability. It has **not** necessarily been probability-calibrated, and it must **not** be treated as a statistical confidence interval or confidence score.

---

## 14. Evaluation Plots

Evaluation curves and confusion matrices are stored under [`reports/evaluation_plots/`](reports/evaluation_plots/):

| Soft Voting Confusion Matrix | Soft Voting ROC Curve | Soft Voting Precision-Recall Curve |
| :---: | :---: | :---: |
| ![Soft Voting Confusion Matrix](reports/evaluation_plots/soft_voting_confusion_matrix.png) | ![Soft Voting ROC Curve](reports/evaluation_plots/soft_voting_roc_curve.png) | ![Soft Voting Precision-Recall Curve](reports/evaluation_plots/soft_voting_precision_recall_curve.png) |

Additional baseline **Combined XGBoost** evaluation plots and global SHAP summary:
- [`reports/evaluation_plots/confusion_matrix.png`](reports/evaluation_plots/confusion_matrix.png)
- [`reports/evaluation_plots/roc_curve.png`](reports/evaluation_plots/roc_curve.png)
- [`reports/evaluation_plots/precision_recall_curve.png`](reports/evaluation_plots/precision_recall_curve.png)
- [`reports/evaluation_plots/shap_summary.png`](reports/evaluation_plots/shap_summary.png)
- Global mean absolute SHAP table: [`reports/shap_feature_importance.csv`](reports/shap_feature_importance.csv)

---

## 15. MLflow Experiment Tracking

- Experiments, parameters, metrics, and evaluation artifacts were logged locally using **MLflow `3.18.2`** backed by SQLite (`mlflow.db`).
- Run logging was performed retrospectively after training to preserve reproducible comparisons across experiments.
- Local MLflow files (`mlflow.db`, `mlruns/`) are excluded from this public repository.

---

## 16. MeridianRisk Application Features

- **Bank-oriented Soft Slate Light UI** (`#E9EEF4` canvas, `#FFFFFF` cards, `#0C203A` header, `#D4DEE9` borders, subtle teal/emerald/crimson status accents, WCAG 2.2 AA contrast targets, `>= 14px` supporting text).
- **Customer Reference Search** with client/server validation, loading state, empty dashboard, and clear `400` / `404` / `500` error handling.
- **Risk Assessment Panel** displaying Customer Reference (with copy button), **Estimated Risk Probability**, **Configured Threshold (`0.50`)**, Final **Good / Bad** result, and an accessible horizontal risk gauge.
- **Clear Review Messaging**:
  - **Bad**: *"Further credit review recommended."*
  - **Good**: *"Below the configured risk review threshold."*
- **Curated Customer Profile Summary**: displays 12 self-descriptive fields across three cards (*Credit Bureau & Enquiries*, *Payment History & Defaults*, *Applicant Profile*). Coded/undocumented fields are intentionally hidden.
- **Expandable Assessment Details**: displays dynamic UTC **Assessment Date** and **Assessment Time**, **Model Name**, **Base Algorithms**, **Deployment Bundle Version**, and **Classification Threshold** (read from `model_info.json`).
- **Health Endpoint**: `GET /health` for container readiness and monitoring.

---

## 17. Technology Stack

- **Machine Learning**: Python `3.10`, `scikit-learn 1.7.2`, `xgboost 3.2.0`, `catboost 1.2.10`, `numpy 2.2.6`, `pandas 2.3.3`, `scipy 1.15.3`, `joblib 1.6.0`
- **Experiment Tracking**: MLflow `3.18.2` (local tracking during development)
- **Web Backend**: FastAPI `0.162.5`, Uvicorn `0.54.0`, Starlette `1.7.0`, Pydantic `2.14.4`, `python-multipart 0.0.32`
- **Frontend**: Jinja2 `3.1.6`, semantic HTML5, responsive CSS3, vanilla JavaScript (no external CDN dependencies)
- **Deployment**: Docker (`python:3.10.22-slim-bookworm`), Railway

---

## 18. Project Structure

```text
bad-debt-prediction-meridianrisk/
├── credit_risk_app/
│   ├── models/
│   │   ├── model_info.json               # Model & deployment bundle metadata
│   │   └── soft_voting_bundle.joblib     # Trained Soft Voting Ensemble (1.28 MB)
│   ├── static/
│   │   ├── css/styles.css                # Soft Slate Light responsive design system
│   │   ├── img/favicon.svg               # Brand mark
│   │   └── js/app.js                     # Progressive enhancement & loading/copy controls
│   ├── templates/
│   │   ├── base.html                     # Shared layout, navy header, footer
│   │   ├── index.html                    # Search, states, dashboard host
│   │   └── partials/
│   │       ├── assessment.html           # Risk result, KPIs, gauge, disclaimer
│   │       ├── assessment_details.html   # Expandable UTC timestamp & bundle metadata
│   │       └── summary.html              # 12 self-descriptive profile fields
│   ├── app.py                            # FastAPI server & unchanged prediction logic
│   ├── requirements.txt                  # Pinned Python dependencies
│   ├── Dockerfile                        # Production container image
│   ├── .dockerignore
│   ├── .railwayignore
│   └── railway.toml                      # Railway build & /health check config
├── notebooks/
│   └── Bad Debt ML.ipynb                 # Sanitized end-to-end modeling notebook
├── reports/
│   ├── model_comparison_15.csv           # 15-experiment comparison table
│   ├── soft_voting_comparison.csv        # Soft Voting vs base Combined models
│   ├── shap_feature_importance.csv       # Global mean |SHAP| table (Combined XGBoost)
│   └── evaluation_plots/                 # Confusion matrices, ROC/PR curves, SHAP summary
├── docs/
│   └── project_architecture.md           # Detailed system & security architecture
├── README.md
└── .gitignore
```

*Detailed flow diagram and architectural notes: [`docs/project_architecture.md`](docs/project_architecture.md).*

---

## 19. Installation & Running Locally

> **Note:** For privacy, `credit_risk_app/models/customers.csv.gz` is not included in this public repository. Running the app locally requires placing a compatible customer lookup CSV (`Customer` column plus the 90 feature columns listed in `model_info.json`) at `credit_risk_app/models/customers.csv.gz`.

```bash
git clone https://github.com/<your-username>/bad-debt-prediction-meridianrisk.git
cd bad-debt-prediction-meridianrisk/credit_risk_app

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000` (health check: `http://127.0.0.1:8000/health`).

---

## 20. Docker Build & Run

```bash
cd credit_risk_app
docker build -t meridian-risk .
docker run -p 8000:8000 meridian-risk
```

The container uses `python:3.10.22-slim-bookworm`, installs `libgomp1` for XGBoost/CatBoost, and launches Uvicorn on `$PORT` (default `8000`).

---

## 21. Railway Deployment Overview

- **Live URL**: [https://meridianrisk-app-production.up.railway.app/](https://meridianrisk-app-production.up.railway.app/)
- Deployed from `credit_risk_app/` using the `Dockerfile` builder and `railway.toml` (`healthcheckPath = "/health"`, `healthcheckTimeout = 120`, `restartPolicyType = "ON_FAILURE"`).
- The runtime customer lookup file (`customers.csv.gz`) resides only inside the approved deployment environment and is never committed to GitHub.

---

## 22. Limitations & Future Enhancements

- **Limitations**: Estimated probabilities are not formally calibrated, no fairness or regulatory-compliance audit has been verified, and authentication / RBAC are not yet implemented.
- **Future Enhancements**:
  - Probability calibration (e.g., isotonic or Platt scaling) evaluated on validation splits.
  - Real-time, customer-specific **SHAP** local attribution panel (replacing global-only importance).
  - Authentication and role-based access control (RBAC) to safely enable technical model diagnostics.
  - Integration with a formal business column dictionary to unlock additional verified customer profile labels.
  - Database-backed customer lookup service replacing the gzipped CSV lookup file.
  - Automated CI/CD tests, drift monitoring, and structured audit logging.
