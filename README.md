<div align="center">

<h1>MeridianRisk — Bad Debt Prediction &amp; Credit Risk Assessment</h1>

<p>
  <strong>An industry-derived Bad Debt Prediction and Credit Risk Assessment implementation developed through ProITbridge training using modified project datasets—covering data preparation, model benchmarking, Soft Voting Ensemble development, MLflow tracking, FastAPI/Jinja2 web serving, Docker, and Railway deployment.</strong>
</p>

<p>
  <a href="https://meridianrisk-app-production.up.railway.app/"><img src="https://img.shields.io/badge/Live_App-Railway-0C203A?style=for-the-badge&logo=railway&logoColor=2DD4BF" alt="Live App on Railway"></a>
  <img src="https://img.shields.io/badge/Python-3.10-0C203A?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10">
  <img src="https://img.shields.io/badge/scikit--learn-1.7.2-153052?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/XGBoost-3.2.0-0F766E?style=for-the-badge" alt="XGBoost">
  <img src="https://img.shields.io/badge/CatBoost-1.2.10-0D9488?style=for-the-badge" alt="CatBoost">
  <img src="https://img.shields.io/badge/MLflow-3.18.2-1E406B?style=for-the-badge&logo=mlflow&logoColor=white" alt="MLflow">
  <img src="https://img.shields.io/badge/FastAPI-0.162.5-0F766E?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Jinja2-3.1.6-334155?style=for-the-badge" alt="Jinja2">
  <img src="https://img.shields.io/badge/Docker-Containerized-0C203A?style=for-the-badge&logo=docker&logoColor=2DD4BF" alt="Docker">
</p>

<p>
  <a href="https://meridianrisk-app-production.up.railway.app/">Live Demo</a> •
  <a href="#application-screenshots">Screenshots</a> •
  <a href="#project-overview">Overview</a> •
  <a href="#model-evaluation-results">Results</a> •
  <a href="#system-architecture">Architecture</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#docker-instructions">Docker</a>
</p>

</div>

---

## Application Screenshots

<div align="center">

<img src="assets/screenshots/01-meridianrisk-landing.png" alt="MeridianRisk landing page before customer assessment" width="96%">
<p><em><strong>Main Landing Page:</strong> Initial state prior to lookup, showing the Customer Reference search bar, 3-step assessment workflow, active ensemble configuration, and portfolio record count.</em></p>

</div>

### Good vs. Bad Risk Assessment Views

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="assets/screenshots/02-good-risk-assessment.png" alt="Good customer credit risk assessment result" width="100%">
      <p><sub><strong>Good Profile Assessment:</strong> Estimated risk probability (<code>0.3226</code>) falls below the <code>0.50</code> policy cutoff (<code>−0.1774</code> below threshold). Displays <em>“Below the configured risk review threshold.”</em></sub></p>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="assets/screenshots/03-bad-risk-assessment.png" alt="Bad customer credit risk assessment result" width="100%">
      <p><sub><strong>Bad Profile Assessment:</strong> Estimated risk probability (<code>0.5877</code>) meets/exceeds the <code>0.50</code> policy cutoff (<code>+0.0877</code> above threshold). Displays <em>“Further credit review recommended.”</em></sub></p>
    </td>
  </tr>
</table>

### Customer Profile Summary &amp; Assessment Details

<table>
  <tr>
    <td width="50%" align="center" valign="top">
      <img src="assets/screenshots/04-good-customer-details.png" alt="Customer profile summary and expanded assessment details for Good profile" width="100%">
      <p><sub><strong>Good Profile Details:</strong> 12 self-descriptive profile fields across three cards plus expanded <em>Assessment Details</em> with dynamic UTC date/time, base algorithms, deployment bundle version, and threshold.</sub></p>
    </td>
    <td width="50%" align="center" valign="top">
      <img src="assets/screenshots/05-bad-customer-details.png" alt="Customer profile summary and expanded assessment details for Bad profile" width="100%">
      <p><sub><strong>Bad Profile Details:</strong> Consistent summary layout and runtime metadata panel distinguishing the deployment bundle version from any model training version.</sub></p>
    </td>
  </tr>
</table>

---

## Project Overview

**MeridianRisk** is an industry-derived **Bad Debt Prediction** and **Credit Risk Assessment** implementation developed through **ProITbridge training** using **modified project datasets**. The implementation follows an industry-oriented credit-risk workflow, covering data preparation, model benchmarking, ensemble development, experiment tracking, and application deployment.

- **Industry-Oriented Workflow:** Structured around real-world consumer credit risk modeling, imbalanced evaluation, and underwriting review practices.
- **Training Adaptation:** Built and trained on modified training datasets provided during ProITbridge coursework (raw source files and original client details are excluded).
- **Individual Technical Work:** End-to-end pipeline implementation, 15-model benchmarking, MLflow experiment tracking, Soft Voting Ensemble packaging, Soft Slate Light FastAPI/Jinja2 UI engineering, Dockerization, and Railway deployment.

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Multi-Source ML Pipeline</h4>
      Merges primary application data with supplementary credit-bureau records into <strong>91,822 unique customers</strong> across <strong>90 predictor features</strong>, with all preprocessing fitted strictly inside scikit-learn pipelines.
    </td>
    <td width="50%" valign="top">
      <h4>15 Benchmark Experiments</h4>
      Evaluates <strong>5 algorithms</strong> across <strong>3 dataset scopes</strong> (Main, Bureau, Combined) using a reused stratified 80:20 split and logs runs retrospectively in <strong>MLflow</strong>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>Soft Voting Ensemble</h4>
      Combines <strong>Combined XGBoost</strong>, <strong>Combined CatBoost</strong>, and <strong>Combined HistGradientBoosting</strong> via equal-weight probability averaging at a configured threshold of <code>0.50</code>.
    </td>
    <td width="50%" valign="top">
      <h4>Bank-Oriented Web Interface</h4>
      Served via <strong>FastAPI</strong> + <strong>Jinja2</strong> using a WCAG 2.2 AA <em>Soft Slate Light</em> theme (<code>#E9EEF4</code> / <code>#FFFFFF</code> / <code>#0C203A</code>), visual risk meter, curated profile summary, and <code>/health</code> check.
    </td>
  </tr>
</table>

> **Provenance &amp; Scope Notice:** This repository represents an individual learner implementation and adaptation—it is **not** the original client deliverable and does **not** imply official endorsement by the original client or ProITbridge. It estimates model-based risk probabilities to **support human credit review**, does **not** automatically approve or reject loans, and outputs raw model probabilities that are **not** formally calibrated or guaranteed confidence scores.

---

## Business Problem

In retail and consumer lending, bad debt (customer defaults) drives direct credit losses and operational review costs. Because defaults represent a small minority of accounts, naive accuracy metrics can mask weak detection of high-risk profiles. Credit analysts benefit from a consistent, interpretable lookup workflow that surfaces elevated risk estimates for closer review while keeping false-alarm review volume manageable.

---

## Project Objectives

- Clean, merge, deduplicate, and audit primary application records with credit-bureau history.
- Benchmark five classification algorithms across three feature scopes (**15 experiments** total).
- Address severe class imbalance (**91.85% Good / 8.15% Bad**) using class weighting and imbalance-aware metrics (**PR-AUC**, **ROC-AUC**, **Recall**, **Balanced Accuracy**).
- Build and validate an equal-weight **Soft Voting Ensemble** over the top Combined-dataset gradient boosting pipelines.
- Track metrics, parameters, and plots locally with **MLflow** and inspect global feature importance via **SHAP**.
- Deliver a clean, responsive, Dockerized **FastAPI** web application deployed on **Railway** without publishing raw or customer-level datasets to GitHub.

---

## Dataset Overview

Two source Excel workbooks were used during offline modeling. Both files—along with the runtime customer lookup file (`customers.csv.gz`)—are **intentionally excluded from this public repository**.

| Source Workbook | Rows | Columns | Duplicate Rows | Repeated Customer IDs | Missing Cells |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main dataset (`Data.xlsm`) | 91,849 | 23 | 0 | 0 | 0 |
| Additional bureau dataset (`Additional_Info.xlsx`) | 104,972 | 76 | 3,346 | 3,644 | 229,086 |

---

## Data Cleaning and Preprocessing

All cleaning steps are documented in [`notebooks/Bad Debt ML.ipynb`](notebooks/Bad%20Debt%20ML.ipynb):

1. **Left Join on `Customer`:** Merged Main and Bureau sources (`95,309 × 99`: `92,177` matched, `3,132` left-only, `0` right-only).
2. **Column Drop:** Removed five specified columns (`AGENCY_AMT`, `MTH_TILL_AGENCY`, `NO_MONTHS_VCR228`, `NO_SUM_VCR053`, `NO_MONTHS_VCR258`).
3. **Deduplication:** Removed `3,460` exact duplicate rows after dropping those columns (`91,849 × 93`, zero repeated Customer IDs).
4. **Target Filtering:** Removed `27` rejected records, producing **`91,822` unique customers**.
5. **Overlapping Column Resolution:** Both sources contained `CD_STS_RESIDENTIAL`. Across `88,461` populated pairs, `88,432` matched and `29` differed; the Main dataset version was retained → `91,822 × 92` (`Customer`, `OUTCOME`, and `90` predictor features).
6. **Missing Values:** `73` columns contain missing values (`257,469` total missing cells), handled inside fitted scikit-learn transformers to prevent data leakage.

---

## Class Imbalance

The final dataset of **91,822 customers** exhibits substantial class imbalance:

| Outcome | Class Label | Customer Count | Share |
| --- | :---: | ---: | ---: |
| **Good** | `0` | 84,341 | 91.85% |
| **Bad** | `1` | 7,481 | 8.15% |

A single **80:20 stratified split** was reused across all experiments so comparisons stay consistent:
- **Training set:** `73,457` rows (`91.85%` Good / `8.15%` Bad)
- **Test set:** `18,365` rows (`16,869` Good / `1,496` Bad)

Because **91.85%** of customers are Good, a trivial classifier predicting only `Good` would score `91.85%` accuracy while missing every default. Evaluation therefore emphasizes **PR-AUC**, **ROC-AUC**, **Recall** (Bad class), and **Balanced Accuracy**.

---

## Feature Engineering

No synthetic ratios or speculative domain features were fabricated, because the business timing and exact code definitions of every source field were not supplied in a formal column dictionary. Source-level predictors were transformed inside scikit-learn `Pipeline` objects fitted **only on the training split**:

- **Numerical features:** median imputation followed by standardization (`StandardScaler`).
- **Categorical features:** missing values filled with literal `"Missing"`, then One-Hot Encoded (`OneHotEncoder`).
- Mixed alphanumeric status fields (`NO_STATUS_VCR183`, `CD_STS_VCR184`) are explicitly treated as categorical and One-Hot Encoded.
- At inference time, the three base pipelines inside `soft_voting_bundle.joblib` each apply their own fitted preprocessor to the raw 90-feature customer record.

---

## Five ML Algorithms

| # | Algorithm | Family |
| :-: | --- | --- |
| 1 | **Logistic Regression** | Linear baseline classifier |
| 2 | **Random Forest** | Bagged decision-tree ensemble |
| 3 | **XGBoost** | Gradient boosted decision trees |
| 4 | **CatBoost** | Symmetric gradient boosted trees |
| 5 | **HistGradientBoosting** | Histogram-based gradient boosting (scikit-learn) |

---

## Three Feature Sets

| Dataset Version | Features | Description |
| --- | ---: | --- |
| **Main** | 18 | Retained application features from the primary dataset |
| **Bureau** | 72 | Retained credit-bureau features from the supplementary dataset |
| **Combined** | 90 | All retained Main + Bureau features with zero duplicate names |

---

## Comparison of 15 Experiments

All results below come directly from [`reports/model_comparison_15.csv`](reports/model_comparison_15.csv), sorted by **PR-AUC**:

| Dataset | Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | PR-AUC | Balanced Accuracy |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Combined | **XGBoost** | 0.7345 | 0.1836 | 0.6551 | 0.2868 | 0.7754 | **0.3086** | 0.6983 |
| Bureau | XGBoost | 0.7473 | 0.1881 | 0.6337 | 0.2900 | 0.7721 | 0.3059 | 0.6955 |
| Bureau | CatBoost | 0.7280 | 0.1805 | 0.6604 | 0.2835 | 0.7741 | 0.3058 | 0.6972 |
| Combined | **CatBoost** | 0.7231 | 0.1787 | 0.6671 | 0.2818 | 0.7763 | 0.3052 | 0.6976 |
| Combined | **HistGradientBoosting** | 0.7209 | 0.1778 | 0.6698 | 0.2811 | 0.7738 | 0.2978 | 0.6976 |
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

## Soft Voting Ensemble Architecture

The final model combines the three strongest **Combined**-dataset gradient boosting pipelines using **equal-weight probability averaging**:

```mermaid
flowchart LR
    classDef input fill:#0C203A,stroke:#0C203A,color:#FFFFFF,stroke-width:1.5px
    classDef model fill:#153052,stroke:#14B8A6,color:#FFFFFF,stroke-width:1.5px
    classDef vote fill:#0F766E,stroke:#0C203A,color:#FFFFFF,stroke-width:2px
    classDef good fill:#ECFDF5,stroke:#047857,color:#064E3B,stroke-width:1.5px
    classDef bad fill:#FEF2F2,stroke:#B91C1C,color:#7F1D1D,stroke-width:1.5px

    X["Customer Record<br/>90 Raw Features"]:::input
    X --> XGB["Combined XGBoost<br/>Fitted Pipeline (w = 1/3)"]:::model
    X --> CAT["Combined CatBoost<br/>Fitted Pipeline (w = 1/3)"]:::model
    X --> HGB["Combined HistGradientBoosting<br/>Fitted Pipeline (w = 1/3)"]:::model

    XGB -->|"P(Bad = 1)"| AVG["Equal-Weight<br/>Probability Average"]:::vote
    CAT -->|"P(Bad = 1)"| AVG
    HGB -->|"P(Bad = 1)"| AVG

    AVG -->|"P &lt; 0.50"| GOOD["Good Profile<br/>Below review threshold"]:::good
    AVG -->|"P &ge; 0.50"| BAD["Bad Profile<br/>Further credit review"]:::bad
```

---

## Model Evaluation Results

Results below come directly from [`reports/soft_voting_comparison.csv`](reports/soft_voting_comparison.csv), evaluated on the **18,365-row 20% holdout set** at classification threshold **`0.50`**:

> **Methodological Note:** The same 80:20 stratified split was reused across the 15-model comparisons, and the 20% holdout results were involved in candidate and ensemble selection. Consequently, the metrics reported below should be interpreted as **comparative holdout results** rather than an untouched final-test estimate. A more rigorous future evaluation would use a separate validation split (or cross-validation) for model selection, followed by an independent final test set used only once.

| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | PR-AUC | Balanced Accuracy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Combined Soft Voting Ensemble** | 0.7276 | 0.1815 | **0.6678** | **0.2854** | **0.7771** | 0.3070 | **0.7003** |
| Combined XGBoost | **0.7325** | **0.1823** | 0.6551 | 0.2852 | 0.7756 | **0.3081** | 0.6972 |
| Combined CatBoost | 0.7224 | 0.1783 | 0.6671 | 0.2814 | 0.7762 | 0.3046 | 0.6972 |
| Combined HistGradientBoosting | 0.7207 | 0.1777 | 0.6698 | 0.2809 | 0.7738 | 0.2977 | 0.6975 |

*Note on minor variance across CSVs:* In the earlier 15-experiment table (`model_comparison_15.csv`), Combined XGBoost logged `PR-AUC 0.3086` / `ROC-AUC 0.7754` / `Balanced Accuracy 0.6983`. The table above uses the synchronized re-evaluation in `soft_voting_comparison.csv` where all four models were scored together on the same test set.

### Why Soft Voting Was Selected

| Metric | Soft Voting | Combined XGBoost | Difference (SV vs. XGB) |
| --- | ---: | ---: | ---: |
| **Recall** | **0.6678** | 0.6551 | `+0.0127` |
| **F1-score** | **0.2854** | 0.2852 | `+0.0002` |
| **ROC-AUC** | **0.7771** | 0.7756 | `+0.0015` |
| **PR-AUC** | 0.3070 | **0.3081** | `−0.0011` |
| **Balanced Accuracy** | **0.7003** | 0.6972 | `+0.0031` |

The **Soft Voting Ensemble** was selected because it delivered a **slightly better overall balance** across the evaluated metrics—achieving higher **Recall**, **F1-score**, **ROC-AUC**, and **Balanced Accuracy**—while diversifying predictions across three distinct gradient boosting implementations.

However, this selection represents a **balanced trade-off rather than an absolute win**: **Combined XGBoost** achieved a marginally higher **PR-AUC** (`0.3081` vs. `0.3070`) and slightly higher **Accuracy** (`0.7325` vs. `0.7276`) and **Precision** (`0.1823` vs. `0.1815`). Similarly, **Combined HistGradientBoosting** alone achieved a slightly higher Recall (`0.6698` vs. `0.6678`).

### Soft Voting Confusion Matrix (`18,365` Test Records, Threshold `0.50`)

| | Predicted Good (`0`) | Predicted Bad (`1`) |
| --- | ---: | ---: |
| **Actual Good (`0`)** | 12,363 | 4,506 |
| **Actual Bad (`1`)** | 497 | 999 |

### Evaluation Plots

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <img src="reports/evaluation_plots/soft_voting_confusion_matrix.png" alt="Soft Voting Confusion Matrix" width="100%">
      <p><sub>Confusion Matrix (Threshold 0.50)</sub></p>
    </td>
    <td width="33%" align="center" valign="top">
      <img src="reports/evaluation_plots/soft_voting_roc_curve.png" alt="Soft Voting ROC Curve" width="100%">
      <p><sub>ROC Curve (AUC 0.7771)</sub></p>
    </td>
    <td width="33%" align="center" valign="top">
      <img src="reports/evaluation_plots/soft_voting_precision_recall_curve.png" alt="Soft Voting Precision-Recall Curve" width="100%">
      <p><sub>Precision–Recall Curve (PR-AUC 0.3070)</sub></p>
    </td>
  </tr>
</table>

Baseline **Combined XGBoost** plots are also preserved in [`reports/evaluation_plots/`](reports/evaluation_plots/) (`confusion_matrix.png`, `roc_curve.png`, `precision_recall_curve.png`).

---

## SHAP Explainability

Global feature importance was analyzed for the baseline **Combined XGBoost** pipeline using native TreeSHAP on **300 sampled test records** (`186` transformed features after One-Hot Encoding).

<div align="center">
  <img src="reports/evaluation_plots/shap_summary.png" alt="Global SHAP Summary Plot for Combined XGBoost" width="75%">
</div>

**Top 10 Global Features by Mean Absolute SHAP** ([`reports/shap_feature_importance.csv`](reports/shap_feature_importance.csv)):

| Rank | Transformed Feature | Mean \|SHAP\| |
| :-: | --- | ---: |
| 1 | `numerical__RISK_SCORE` | 0.2917 |
| 2 | `numerical__SCORE_CR22` | 0.2733 |
| 3 | `numerical__NO_SCORE` | 0.1601 |
| 4 | `numerical__NO_ADDRESS_AT_MONTHS` | 0.0861 |
| 5 | `numerical__NO_SCORE_CR21` | 0.0777 |
| 6 | `categorical__LICENCE_AVAILABLE_Driver Licence Check Missing` | 0.0702 |
| 7 | `categorical__CD_OCCUPATION_E` | 0.0615 |
| 8 | `numerical__NO_MONTHS_OLDEST_ACCOUNT` | 0.0572 |
| 9 | `numerical__CREDIT_CARD_AMT_CR22` | 0.0400 |
| 10 | `numerical__ENQUIRY_CNT_CR21` | 0.0385 |

> **Important:** These values represent **global** importance for the baseline Combined XGBoost model—not individual customer-level explanations for the Soft Voting Ensemble. For that reason, the live web UI intentionally **hides** the SHAP explanation panel until genuine customer-specific attributions are computed at runtime.

---

## MLflow Experiment Tracking

- Local experiment runs, parameters, metrics, and evaluation plots were tracked retrospectively using **MLflow `3.18.2`** backed by SQLite (`mlflow.db`).
- Local tracking files (`mlflow.db`, `mlruns/`) are excluded from this public repository; exported CSV tables and plots are preserved under [`reports/`](reports/).

---

## System Architecture

```mermaid
flowchart TB
    classDef data fill:#E9EEF4,stroke:#40516A,color:#14263D,stroke-width:1.5px
    classDef ml fill:#153052,stroke:#0C203A,color:#FFFFFF,stroke-width:1.5px
    classDef track fill:#1E406B,stroke:#94A3B8,color:#FFFFFF,stroke-width:1.5px
    classDef ensemble fill:#0F766E,stroke:#0C203A,color:#FFFFFF,stroke-width:2px
    classDef app fill:#0C203A,stroke:#2DD4BF,color:#FFFFFF,stroke-width:1.5px
    classDef cloud fill:#0D9488,stroke:#0C203A,color:#FFFFFF,stroke-width:1.5px

    subgraph Offline["Offline Training &amp; Validation"]
        RAW["Raw Datasets (Excluded)<br/>Data.xlsm + Additional_Info.xlsx"]:::data
        CLEAN["Cleaning &amp; Merge<br/>91,822 Unique Customers"]:::data
        SETS["Feature Sets<br/>Main (18) • Bureau (72) • Combined (90)"]:::data
        EXP["15 Model Experiments<br/>5 Algorithms × 3 Sets"]:::ml
        MLF["MLflow Tracking<br/>(Local SQLite + Reports)"]:::track
        SHAP["Global TreeSHAP<br/>(Combined XGBoost)"]:::track

        RAW --> CLEAN --> SETS --> EXP
        EXP --> MLF
        EXP --> SHAP
        EXP --> B1["Combined XGBoost"]:::ml
        EXP --> B2["Combined CatBoost"]:::ml
        EXP --> B3["Combined HistGradientBoosting"]:::ml

        B1 --> SV["Soft Voting Ensemble<br/>Equal-Weight Avg • Threshold 0.50"]:::ensemble
        B2 --> SV
        B3 --> SV
        SV --> BUNDLE["Deployment Bundle<br/>soft_voting_bundle.joblib + model_info.json"]:::data
    end

    subgraph Serving["Online Inference &amp; Deployment"]
        LOOKUP["Private Lookup CSV<br/>customers.csv.gz (Not in Git)"]:::data
        API["FastAPI Backend<br/>credit_risk_app/app.py"]:::app
        UI["Jinja2 Frontend<br/>Soft Slate Light Theme"]:::app
        RW["Docker → Railway<br/>GET /health • POST /predict"]:::cloud

        BUNDLE --> API
        LOOKUP --> API
        API <--> UI
        UI --> RW
    end
```

See [`docs/project_architecture.md`](docs/project_architecture.md) for component-level flow notes and security boundaries.

---

## Application Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Soft Slate Light Banking UI</h3>
      Calm fintech palette (<code>#E9EEF4</code> background, <code>#FFFFFF</code> cards, <code>#0C203A</code> header, <code>#D4DEE9</code> borders), <code>&ge; 14px</code> supporting text, <code>15.5px</code> body text, and WCAG 2.2 AA contrast.
    </td>
    <td width="50%" valign="top">
      <h3>Customer Reference Search</h3>
      Numeric reference lookup with clear button, copy-reference control, inline loading state with progress bar, empty initial dashboard, and clean <code>400</code> / <code>404</code> / <code>500</code> error states.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Visual Risk Gauge &amp; Guidance</h3>
      Accessible <code>role="meter"</code> scale from <code>0.00</code> to <code>1.00</code> marking the <code>0.50</code> policy cutoff, probability delta, and restrained review guidance for Good and Bad outcomes.
    </td>
    <td width="50%" valign="top">
      <h3>Curated Profile &amp; Metadata</h3>
      Displays <strong>12 self-descriptive fields</strong> across 3 cards (hiding undocumented codes) plus a collapsed <em>Assessment Details</em> drawer showing dynamic UTC timestamp, model config, and deployment bundle version.
    </td>
  </tr>
</table>

---

## Deployment Architecture

| Layer | Configuration | Details |
| --- | --- | --- |
| **Runtime** | `python:3.10.22-slim-bookworm` | Installs `libgomp1` and `ca-certificates` for XGBoost/CatBoost compatibility |
| **Dependencies** | `credit_risk_app/requirements.txt` | Pinned versions including `fastapi==0.162.5`, `uvicorn==0.54.0`, `Jinja2==3.1.6`, `scikit-learn==1.7.2`, `xgboost==3.2.0`, `catboost==1.2.10` |
| **Server Command** | `Dockerfile` `CMD` | `exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}` |
| **Static Assets** | FastAPI `StaticFiles` | Mounts **only** `static/` at `/static` (`models/` is never served publicly) |
| **Healthcheck** | `credit_risk_app/railway.toml` | `builder = "DOCKERFILE"`, `healthcheckPath = "/health"`, `healthcheckTimeout = 120`, `restartPolicyType = "ON_FAILURE"` (max 3 retries) |

---

## Project Structure

<details>
<summary><strong>Click to expand full repository directory structure</strong></summary>

```text
bad-debt-prediction-meridianrisk/
├── assets/
│   └── screenshots/
│       ├── 01-meridianrisk-landing.png
│       ├── 02-good-risk-assessment.png
│       ├── 03-bad-risk-assessment.png
│       ├── 04-good-customer-details.png
│       └── 05-bad-customer-details.png
├── credit_risk_app/
│   ├── models/
│   │   ├── model_info.json               # Bundle metadata & 90 feature names
│   │   └── soft_voting_bundle.joblib     # Trained ensemble (1.28 MB)
│   ├── static/
│   │   ├── css/styles.css                # Soft Slate Light responsive design system
│   │   ├── img/favicon.svg               # Vector brand emblem
│   │   └── js/app.js                     # Validation, loading state & copy button
│   ├── templates/
│   │   ├── base.html                     # Header, layout shell & compliance footer
│   │   ├── index.html                    # Search bar, states & assessment host
│   │   └── partials/
│   │       ├── assessment.html           # KPIs, visual risk meter & verdict banner
│   │       ├── assessment_details.html   # Expandable UTC timestamp & metadata
│   │       └── summary.html              # 12 self-descriptive profile fields
│   ├── app.py                            # FastAPI routes & inference logic
│   ├── requirements.txt                  # Pinned Python dependencies
│   ├── Dockerfile                        # Production container build
│   ├── .dockerignore
│   ├── .railwayignore
│   └── railway.toml                      # Railway build & /health check config
├── docs/
│   └── project_architecture.md           # Architecture & security boundary notes
├── notebooks/
│   └── Bad Debt ML.ipynb                 # Sanitized end-to-end modeling notebook
├── reports/
│   ├── model_comparison_15.csv           # 15-experiment comparison table
│   ├── soft_voting_comparison.csv        # Soft Voting vs. base Combined models
│   ├── shap_feature_importance.csv       # Global mean |SHAP| (Combined XGBoost)
│   └── evaluation_plots/                 # Confusion matrices, ROC, PR & SHAP plots
├── README.md
└── .gitignore
```

</details>

---

## Quick Start

### Prerequisite: Private Customer Lookup File

This public repository **does not include** `credit_risk_app/models/customers.csv.gz`. At startup, `credit_risk_app/app.py` explicitly verifies that all three files exist:

- `credit_risk_app/models/soft_voting_bundle.joblib` *(included in repository)*
- `credit_risk_app/models/model_info.json` *(included in repository)*
- `credit_risk_app/models/customers.csv.gz` *(must be obtained separately via an approved source)*

**Without `customers.csv.gz`, the application raises `FileNotFoundError` and cannot start.** The file must contain a unique `Customer` ID column plus the 90 feature columns listed in `credit_risk_app/models/model_info.json`.

### Local Setup

```bash
git clone https://github.com/itzzkishore/bad-debt-prediction-meridianrisk.git
cd bad-debt-prediction-meridianrisk
```

Place your approved lookup file at `credit_risk_app/models/customers.csv.gz`, then install and run:

```bash
cd credit_risk_app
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

## Docker Instructions

Inspecting `credit_risk_app/Dockerfile`:
- The build expects **`credit_risk_app/` as the Docker build context** (`COPY requirements.txt .` and `COPY . .` into `WORKDIR /app`).
- `credit_risk_app/.dockerignore` intentionally does **not** ignore `models/customers.csv.gz`, so the lookup file placed locally at `credit_risk_app/models/customers.csv.gz` is copied into `/app/models/` during the build.
- Because the public repository omits `customers.csv.gz`, **a fresh clone cannot build a working container until you supply the approved lookup file** at that exact path.

From the repository root:

```bash
# 1. Verify the prerequisite file exists locally before building
#    credit_risk_app/models/customers.csv.gz

# 2. Build using credit_risk_app/ as the build context
docker build -f credit_risk_app/Dockerfile -t meridian-risk credit_risk_app

# 3. Run the container
docker run -p 8000:8000 meridian-risk
```

Equivalently, from inside `credit_risk_app/`:

```bash
cd credit_risk_app
docker build -t meridian-risk .
docker run -p 8000:8000 meridian-risk
```

Visit `http://127.0.0.1:8000` (or `http://127.0.0.1:8000/health`).

---

## Railway Deployment

- **Live URL:** [https://meridianrisk-app-production.up.railway.app/](https://meridianrisk-app-production.up.railway.app/)
- **Health Endpoint:** `GET /health` → verified returning `HTTP 200` with `{"status":"healthy","project":"Bad Debt Prediction","model":"Soft Voting Ensemble","customer_records":91822,"feature_count":90}`.
- **Service Configuration:** Uses `credit_risk_app/` as the service root directory with [`credit_risk_app/railway.toml`](credit_risk_app/railway.toml) (`builder = "DOCKERFILE"`, `dockerfilePath = "Dockerfile"`, `healthcheckPath = "/health"`, `healthcheckTimeout = 120`).
- **Data Handling:** The required `customers.csv.gz` lookup asset resides only in the approved deployment environment and is never committed to GitHub.

---

## Security, Limitations, and Future Improvements

### Current Security &amp; Usage Limitations
- **No authentication or RBAC** is implemented; all routes are currently unauthenticated.
- This repository presents an **industry-derived training implementation developed through ProITbridge using modified project datasets**. It is intended for technical demonstration and portfolio review, and is **not** an approved production banking system or a substitute for validated lending decisions.
- Provides **model-estimated probabilities** to support human review; does **not** automatically approve or reject loans.
- Probabilities are **not formally calibrated**, and no formal fairness, bias, or regulatory-compliance audit has been completed.
- Technical diagnostics and global SHAP breakdowns are intentionally hidden from the UI until proper authentication and customer-specific explanations are built.
- Production use would require authentication, authorization, TLS/network controls, audit logging, secret management, and a secured database instead of a local CSV lookup file.

### Future Improvements
- Probability calibration (Platt scaling or isotonic regression) evaluated on a dedicated calibration split.
- Real-time, customer-specific **SHAP** local attribution explanations.
- Authentication and role-based access control (RBAC) for restricted technical model diagnostics.
- Formal business column dictionary integration to unlock additional verified profile fields.
- PostgreSQL / managed database lookup replacing `customers.csv.gz`.
- Automated CI/CD test suite, model drift monitoring, and structured request auditing.

---

## Author

<div align="center">

**Kishorekumar S**
*Aspiring AI/ML Engineer | EEE Graduate | Chennai, India*

[![GitHub](https://img.shields.io/badge/GitHub-itzzkishore-0C203A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/itzzkishore)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-kishorekumar--eee-0F766E?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/kishorekumar-eee)
[![Email](https://img.shields.io/badge/Email-kishorekumar.eee08%40gmail.com-153052?style=for-the-badge&logo=gmail&logoColor=white)](mailto:kishorekumar.eee08@gmail.com)

</div>
