# RouteShield

**Intelligent Delivery Risk Analytics**

RouteShield is a machine learning application that predicts whether an e-commerce order is likely to be delivered late. It helps users analyze delivery performance, identify risky orders, compare prediction models, and understand the factors influencing delivery risks.

## Key Features

- **Delivery Overview:** Explore delivery rates, shipping trends, and order patterns through interactive dashboards.
- **Risk Prediction:** Estimate the probability of late delivery for an individual order.
- **Batch Analysis:** Upload CSV files to analyze multiple orders and download prediction results.
- **Model Comparison:** Compare Logistic Regression, XGBoost, and a historical shipping-mode baseline.
- **Prediction Explanations:** Understand which order details influence delivery risk using SHAP.
- **Customer Segmentation:** Group customers based on delivery patterns using K-Means clustering.
- **Data Exploration:** Examine delivery trends, data quality, and relationships between different order attributes.

## Dashboard Preview

### Overview Dashboard

![RouteShield Overview Dashboard](docs/screenshots/02_overview_dashboard.png)

### Risk Predictor

![RouteShield Risk Predictor](docs/screenshots/03_risk_predictor.png)

## Key Insights

- Around **54.82% of orders** in the full dataset were delivered late.
- **XGBoost achieved the highest F1-score** among the two machine learning models in the full-dataset evaluation.
- **Logistic Regression achieved higher precision** than XGBoost in the same evaluation.
- Shipping mode was the strongest factor in the model's SHAP explanations.
- Customer segmentation reveals groups with different late-delivery rates.

## Dataset and Model Results

RouteShield uses the **DataCo SMART Supply Chain for Big Data Analysis** dataset, covering historical e-commerce orders from 2015 to 2018.

| Dataset | Records | Unique Orders |
|---|---:|---:|
| Full Dataset | 180,519 | 65,752 |
| Bundled Sample | 1,000 | 994 |

The application uses pre-shipment order information to predict late-delivery risk and excludes post-shipment information from model features.

### Full-Dataset Model Performance

The following results are from the precomputed chronological evaluation, using a decision threshold of 0.50.

| Model | F1-Score | Precision | Recall | ROC-AUC |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.6531 | 0.8515 | 0.5297 | 0.7241 |
| XGBoost | 0.6648 | 0.7743 | 0.5825 | 0.7233 |

## Technology Stack

- **Programming:** Python, Pandas, NumPy
- **Machine Learning:** Scikit-learn, XGBoost
- **Explainability:** SHAP
- **Segmentation:** K-Means, PCA
- **Dashboard:** Streamlit, Plotly
- **Experiment Tracking:** MLflow
- **Testing & Code Quality:** Pytest, Hypothesis, Mypy, Ruff
- **Containerization:** Docker, Docker Compose

## Installation and Execution

**Requirements:** Python 3.12 or higher.

```powershell
git clone https://github.com/Jyothsnasabbavarapu8688/RouteShield.git
cd RouteShield

python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -e .
streamlit run app/streamlit_app.py
```

Open `http://localhost:8501` in your browser.

### Run with Docker

```powershell
docker compose up --build
```

Open `http://localhost:8502`.

### Run Tests

Install development dependencies and run the test suite:

```powershell
pip install -e ".[dev]"
pytest tests/ --tb=short -q
```

**Verified test result:** 273 tests passed.

## Project Structure

```text
RouteShield/
├── .github/          # GitHub workflows and templates
├── .streamlit/       # Streamlit configuration
├── app/              # Application interface and pages
├── application/      # Application workflows
├── domain/           # Core business logic
├── adapters/         # Data, ML, and visualization components
├── artifacts/        # Model artifacts and evaluation results
├── data/             # Dataset samples and metrics
├── docs/             # Documentation and screenshots
├── notebooks/        # Exploratory analysis
├── reports/          # Evaluation reports
├── scripts/          # Utility and training scripts
├── tests/            # Automated tests
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── pyproject.toml
└── requirements.txt
```
